from app.services.supabase_service import supabase


class StorageService:

    def save_fhir_record(
        self,
        patient_health_id,
        fhir_bundle
    ):

        response = supabase.table(
            "fhir_records"
        ).insert({

            "patient_health_id":
            patient_health_id,

            "fhir_json":
            fhir_bundle

        }).execute()

        return response.data

    def get_patient_records(
        self,
        patient_health_id
    ):

        response = supabase.table(
            "fhir_records"
        ).select("*").eq(
            "patient_health_id",
            patient_health_id
        ).execute()

        # Extract individual resources from FHIR bundles
        all_resources = []
        for record in response.data:
            fhir_bundle = record.get("fhir_json", {})
            
            # Handle case where fhir_json is a string
            if isinstance(fhir_bundle, str):
                import json
                try:
                    fhir_bundle = json.loads(fhir_bundle)
                except:
                    continue
            
            # Extract resources from bundle entries
            if isinstance(fhir_bundle, dict):
                entries = fhir_bundle.get("entry", [])
                for entry in entries:
                    resource = entry.get("resource")
                    if resource:
                        all_resources.append(resource)
        
        return all_resources