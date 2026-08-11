Issue: Jenkins Build Failure

Common Causes:
- Git checkout failure
- Authentication issue
- Maven dependency failure
- npm install failure
- Docker build failure
- Docker push failure
- Helm deployment failure
- Kubernetes deployment failure
- SonarQube failure
- Trivy scan failure

Important Evidence:
- Exit code
- Failed stage
- Authentication errors
- Dependency errors
- Build errors

Checks:
Review failed stage.
Review stack trace.
Review exit code.

Risk:
High if production deployment blocked.
Medium if non-prod pipeline.
Low if development pipeline.
