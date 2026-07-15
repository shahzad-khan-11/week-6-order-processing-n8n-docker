#!/bin/sh
echo "=================================================="
echo "Starting n8n with auto-importing..."
echo "=================================================="

# Only import the workflow if n8n database does not exist yet.
# This prevents overwriting manual activation status on restarts.
if [ ! -f /home/node/.n8n/database.sqlite ]; then
  echo "Database not found. Importing workflow for the first time..."
  n8n import:workflow --input=/etc/n8n/n8n_workflow.json
else
  echo "Database found. Skipping auto-import to preserve workflow status."
fi

# Start n8n normally by invoking the original entrypoint.
exec /docker-entrypoint.sh "$@"
