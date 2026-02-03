# Outreach Tracker (Azure Functions + Blob Trigger)

A portfolio-ready prototype demonstrating an **event-driven ingestion workflow** for outreach activity data using **Azure Functions (Python)** and **Azure Blob Storage patterns**, validated locally with **Azurite**.

This project was designed to mirror real enterprise/healthcare constraints (restricted Windows environments, local emulation) while showcasing core cloud infrastructure skills: triggers, storage integration, runtime configuration, and repeatable workflows.

---

## What it does

- Stores outreach activity tracking in an Excel workbook.
- Uploading the workbook to Blob Storage triggers a serverless Azure Function (Blob Trigger).
- The function is positioned to ingest/validate/transform the data for future reporting and storage.

---

## Skills demonstrated

- Azure Functions Core Tools (Runtime v4)
- Python Azure Functions (v2 programming model via `function_app.py`)
- Blob Trigger configuration + function indexing
- Local Azure Storage emulation using Azurite
- Practical troubleshooting: storage connectivity, local tooling, runtime logs

---

## Demo (local)

