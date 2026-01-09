# Part 3 – Model Deployment & Monitoring

## API Design
A Flask API was built with the following endpoints:
- `/health` – system health check
- `/train` – retrain model
- `/predict` – generate revenue forecasts
- `/logfile` – view prediction logs

## Testing Strategy
Unit tests were implemented for:
- API endpoints
- Model loading
- Logging functionality

All tests can be executed using a single command:

## Logging & Monitoring
Predictions are logged to disk and analyzed post-production using a monitoring script that visualizes prediction trends over time.

## Deployment
The application, model, and tests are containerized using Docker to ensure portability and reproducibility.

## Conclusion
The deployed system meets enterprise workflow standards including automation, testing, monitoring, and reproducibility.

