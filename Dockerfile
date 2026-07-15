FROM n8nio/n8n:latest

# Switch to root to configure the container files
USER root

# Copy workflow file
COPY n8n_workflow.json /etc/n8n/n8n_workflow.json

# Copy and set up the startup script wrapper
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Revert to the default node user for safety
USER node

# Execute our wrapper script
ENTRYPOINT ["/entrypoint.sh"]
