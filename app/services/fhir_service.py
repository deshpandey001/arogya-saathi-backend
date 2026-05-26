import uuid
from datetime import datetime


class FHIRService:

    def generate_bundle(
        self,
        entities
    ):

        bundle = {
            "resourceType": "Bundle",
            "type": "collection",
            "entry": []
        }

        # -----------------------------
        # MEDICATIONS
        # -----------------------------
        for med in entities.get("medications", []):

            medication = {
                "resource": {
                    "resourceType": "MedicationRequest",
                    "id": str(uuid.uuid4()),
                    "status": "active",
                    "intent": "order",

                    "medicationCodeableConcept": {
                        "text": med.get("name", "")
                    },

                    "dosageInstruction": [
                        {
                            "text":
                            f"{med.get('dosage', '')} | "
                            f"{med.get('frequency', '')}"
                        }
                    ]
                }
            }

            bundle["entry"].append(medication)

        # -----------------------------
        # CONDITIONS
        # -----------------------------
        for condition in entities.get("conditions", []):

            cond = {
                "resource": {
                    "resourceType": "Condition",
                    "id": str(uuid.uuid4()),

                    "clinicalStatus": {
                        "coding": [
                            {
                                "system":
                                "http://terminology.hl7.org/CodeSystem/condition-clinical",

                                "code": "active"
                            }
                        ]
                    },

                    "code": {
                        "text": condition
                    }
                }
            }

            bundle["entry"].append(cond)

        # -----------------------------
        # TESTS
        # -----------------------------
        for test in entities.get("tests", []):

            observation = {
                "resource": {
                    "resourceType": "Observation",
                    "id": str(uuid.uuid4()),

                    "status": "final",

                    "code": {
                        "text": test
                    },

                    "effectiveDateTime":
                    datetime.utcnow().isoformat()
                }
            }

            bundle["entry"].append(observation)

        return bundle