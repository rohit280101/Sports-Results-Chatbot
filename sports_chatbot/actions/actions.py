import json
import os
from typing import Any, Text, Dict, List

from rasa_sdk import Action, Tracker
from rasa_sdk.events import SlotSet
from rasa_sdk.executor import CollectingDispatcher


# Path to match data relative to the project root (sports_chatbot/)
MATCH_DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "match_data.json")


class ActionFetchResult(Action):
    """Custom action to look up a match result from match_data.json."""

    def name(self) -> Text:
        # Rasa uses this name to reference the action in domain.yml and rules/stories
        return "action_fetch_result"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        # Retrieve slot values filled by the result_form
        sport_type = tracker.get_slot("sport_type")
        stadium_location = tracker.get_slot("stadium_location")
        scorer_name = tracker.get_slot("scorer_name")

        # Normalise to lowercase for case-insensitive comparison
        sport_type_norm = sport_type.lower().strip() if sport_type else ""
        stadium_norm = stadium_location.lower().strip() if stadium_location else ""

        # Load the match data file
        try:
            data_path = os.path.abspath(MATCH_DATA_PATH)
            with open(data_path, "r", encoding="utf-8") as f:
                matches = json.load(f)
        except FileNotFoundError:
            dispatcher.utter_message(text="Sorry, the match database could not be found.")
            return []
        except json.JSONDecodeError:
            dispatcher.utter_message(text="Sorry, there was an error reading the match database.")
            return []

        # Search for a record matching both sport_type and stadium_location
        matched_record = None
        for record in matches:
            record_sport = record.get("sport_type", "").lower().strip()
            record_stadium = record.get("stadium_location", "").lower().strip()

            # Primary match: both sport and stadium must match
            if record_sport == sport_type_norm and record_stadium == stadium_norm:
                matched_record = record
                break

        # If no exact match, try matching on sport_type alone as a fallback
        if not matched_record:
            for record in matches:
                record_sport = record.get("sport_type", "").lower().strip()
                if record_sport == sport_type_norm:
                    matched_record = record
                    break

        # Return the result summary or a not-found message
        if matched_record:
            summary = matched_record.get("result_summary", "No summary available.")
            dispatcher.utter_message(text=summary)
        else:
            dispatcher.utter_message(
                text="Sorry, I couldn't find a result for that match."
            )

        # Return empty list — no slot events to set after this action
        return []


class ActionResetSlots(Action):
    """Clears all form slots so a new query starts clean after an interruption."""

    def name(self) -> Text:
        return "action_reset_slots"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:
        return [
            SlotSet("sport_type", None),
            SlotSet("stadium_location", None),
            SlotSet("scorer_name", None),
            SlotSet("tournament_name", None),
            SlotSet("match_date", None),
        ]
