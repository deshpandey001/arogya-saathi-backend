from collections import Counter


class AnalyticsService:

    def generate_analytics(
        self,
        records
    ):

        medicines = []
        conditions = []
        tests = []

        total_visits = 0

        if not records:
            # Return empty analytics if no records
            return {
                "total_visits": 0,
                "top_medicines": [],
                "top_conditions": [],
                "top_tests": []
            }

        total_visits = len(records)

        for record in records:
            try:
                # Handle both new format (individual resources) and old format (bundles)
                if isinstance(record, dict) and record.get("resourceType"):
                    # New format: individual FHIR resource
                    resource = record
                    resource_type = resource.get("resourceType")

                    # --------------------------------
                    # MEDICATIONS
                    # --------------------------------
                    if resource_type == "MedicationRequest":

                        med_name = resource.get(
                            "medicationCodeableConcept",
                            {}
                        ).get("text")

                        if med_name:
                            medicines.append(med_name)

                    # --------------------------------
                    # CONDITIONS
                    # --------------------------------
                    elif resource_type == "Condition":

                        condition = resource.get(
                            "code",
                            {}
                        ).get("text")

                        if condition:
                            conditions.append(condition)

                    # --------------------------------
                    # TESTS
                    # --------------------------------
                    elif resource_type == "Observation":

                        test = resource.get(
                            "code",
                            {}
                        ).get("text")

                        if test:
                            tests.append(test)
                else:
                    # Old format: bundle with entries (fallback)
                    bundle = record.get("fhir_json") if isinstance(record, dict) else record

                    if isinstance(bundle, str):
                        import json
                        try:
                            bundle = json.loads(bundle)
                        except:
                            continue

                    if not isinstance(bundle, dict):
                        continue

                    for entry in bundle.get("entry", []):

                        resource = entry.get("resource", {})

                        resource_type = resource.get(
                            "resourceType"
                        )

                        # --------------------------------
                        # MEDICATIONS
                        # --------------------------------
                        if resource_type == "MedicationRequest":

                            med_name = resource.get(
                                "medicationCodeableConcept",
                                {}
                            ).get("text")

                            if med_name:
                                medicines.append(med_name)

                        # --------------------------------
                        # CONDITIONS
                        # --------------------------------
                        elif resource_type == "Condition":

                            condition = resource.get(
                                "code",
                                {}
                            ).get("text")

                            if condition:
                                conditions.append(condition)

                        # --------------------------------
                        # TESTS
                        # --------------------------------
                        elif resource_type == "Observation":

                            test = resource.get(
                                "code",
                                {}
                            ).get("text")

                            if test:
                                tests.append(test)
            except Exception as e:
                print(f"Error processing record: {e}")
                continue

        analytics = {

            "total_visits":
            total_visits,

            "top_medicines":
            Counter(medicines).most_common(5),

            "top_conditions":
            Counter(conditions).most_common(5),

            "top_tests":
            Counter(tests).most_common(5)
        }

        return analytics