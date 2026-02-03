import logging
import azure.functions as func

app = func.FunctionApp()

@app.function_name(name="OutreachIngestor")
@app.blob_trigger(
    arg_name="myblob",
    path="outreach-uploads/{name}",
    connection="AzureWebJobsStorage"
)
def outreach_ingestor(myblob: func.InputStream):
   logging.info(f"Blob trigger fired. Name={myblob.name} Size={myblob.length} bytes")