from flask import Flask, request, jsonify
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

AZURE_STORAGE_KEY = os.getenv("AZURE_STORAGE_KEY")
AZURE_STORAGE_ACCOUNT = os.getenv("AZURE_STORAGE_ACCOUNT")

CONNECTION_STRING = "DefaultEndpointsProtocol=https;AccountName=AZURE_STORAGE_ACCOUNT;AccountKey=AZURE_STORAGE_KEY;EndpointSuffix=core.windows.net"
CONTAINER_NAME = "data"


blob_service_client = BlobServiceClient.from_connection_string(CONNECTION_STRING)
container_client = blob_service_client.get_container_client(CONTAINER_NAME)


@app.route("/list-files", methods=["GET"])
def list_files():
    folder_name = request.args.get("folder")

    blobs = container_client.list_blobs(name_starts_with=f"{folder_name}/")

    files = [blob.name.split("/")[-1] for blob in blobs if blob.name.split("/")[-1]]

    return jsonify(files)


if __name__ == "__main__":
    app.run(debug=True)
