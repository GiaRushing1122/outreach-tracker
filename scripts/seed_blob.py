from pathlib import Path
from azure.storage.blob import BlobServiceClient

CONNECTION_STRING = "UseDevelopmentStorage=true"
CONTAINER_NAME = "outreach-uploads"
FILE_PATH = Path(__file__).resolve().parents[1] / "sample-data" / "Outreach_Tracker_Template_MockData.xlsx"

def main():
    if not FILE_PATH.exists():
        raise FileNotFoundError(f"Could not find: {FILE_PATH}")

    service = BlobServiceClient.from_connection_string(CONNECTION_STRING)
    container = service.get_container_client(CONTAINER_NAME)

    # Create container if needed
    try:
        container.create_container()
        print(f"✅ Created container: {CONTAINER_NAME}")
    except Exception:
        print(f"ℹ️ Container already exists: {CONTAINER_NAME}")

    blob_name = FILE_PATH.name
    blob = container.get_blob_client(blob_name)

    with open(FILE_PATH, "rb") as f:
        blob.upload_blob(f, overwrite=True)

    print(f"✅ Uploaded blob: {blob_name}")
    print("➡️ Check your func host terminal for the trigger firing.")

if __name__ == "__main__":
    main()
