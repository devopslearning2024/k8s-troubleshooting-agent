Issue: Service Not Accessible

Meaning:
The application pod may be running, but users cannot access it through the Kubernetes Service, Ingress, LoadBalancer, or application URL.

Common Causes:
1. Service selector does not match pod labels
2. Wrong service port
3. Wrong targetPort
4. Pod not Ready
5. No endpoints attached to service
6. Ingress misconfiguration
7. NetworkPolicy blocking traffic
8. Application listening on wrong port
9. LoadBalancer not provisioned
10. DNS resolution issue

What to Check:
kubectl get svc -n NAMESPACE
kubectl describe svc SERVICE_NAME -n NAMESPACE
kubectl get endpoints -n NAMESPACE
kubectl get ingress -n NAMESPACE
kubectl describe ingress INGRESS_NAME -n NAMESPACE
kubectl get pods -n NAMESPACE --show-labels

Important Evidence:
- Endpoints: <none>
- Connection refused
- 502 Bad Gateway
- 503 Service Unavailable
- Ingress backend unavailable
- Service has no endpoints
- LoadBalancer pending
- DNS resolution failure

Safe Verification Commands:

Service:
kubectl get svc -n NAMESPACE
kubectl describe svc SERVICE_NAME -n NAMESPACE

Endpoints:
kubectl get endpoints -n NAMESPACE

Pods:
kubectl get pods -n NAMESPACE --show-labels

Ingress:
kubectl get ingress -n NAMESPACE
kubectl describe ingress INGRESS_NAME -n NAMESPACE

DNS:
kubectl get svc -A

Common Production Scenarios:

Scenario 1:
Service selector:

app=frontend

Pod label:

app=frontend-v2

Result:
No endpoints attached to service.

Evidence:
Endpoints: <none>

------------------------------------------------

Scenario 2:
Service:

port: 80
targetPort: 8080

Application actually listens on:

3000

Result:
Connection refused.

------------------------------------------------

Scenario 3:
Ingress points to:

frontend-service:80

Service actually exposes:

8080

Result:
502/503 errors.

------------------------------------------------

Scenario 4:
Pod running but not Ready.

Result:
Service excludes pod from endpoints.

Evidence:
Ready 0/1

------------------------------------------------

Scenario 5:
NetworkPolicy blocks traffic.

Result:
Application reachable from node but not from other pods.

Suggested Fix:
- Verify pod labels and service selectors.
- Verify service port and targetPort.
- Verify pod readiness.
- Verify ingress backend configuration.
- Verify endpoints exist.
- Verify application is listening on expected port.
- Review network policies.

Risk Level:
High:
Customer-facing application unavailable.

Medium:
Internal service inaccessible.

Low:
Only test environment affected.
