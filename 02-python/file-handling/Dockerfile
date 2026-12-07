
# 1. Base image: Python 3.14 on Alpine Linux
FROM python:3.14-alpine

# 2. Set the application working directory
WORKDIR /app

# 3. Create a non-root user matching the host UID/GID
RUN addgroup -g 1004 appgroup && \
    adduser -D -u 1004 -G appgroup appuser

# 4. Create the report directory structure
RUN mkdir -p /app/reports/server/daily \
             /app/reports/server/analysis

# 5. Copy the application into the image
COPY report_analyzer.py .

# 6. Run the application as a non-root user
USER appuser

# 7. Execute the report analyzer
CMD ["python", "report_analyzer.py"]

# Note - No exposed ports as this is a scheduled batch job & not a web-service
