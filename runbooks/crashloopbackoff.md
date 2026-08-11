Issue: CrashLoopBackOff

Meaning:
The container starts, crashes, and Kubernetes keeps trying to restart it.

Common Causes:
1. Application startup error
2. Missing environment variable
3. Missing Secret or ConfigMap
4. Wrong command or entrypoint
5. Database/API dependency not reachable
6. Liveness probe killing the container
7. Memory limit issue / OOMKilled
8. Recent bad image deployment

What to Check:
kubectl get pod POD -n NAMESPACE
kubectl describe pod POD -n NAMESPACE
kubectl logs POD -n NAMESPACE --tail=50
kubectl logs POD -n NAMESPACE --previous --tail=50
kubectl get events -n NAMESPACE --sort-by=.lastTimestamp

Important Evidence:
- Restart count increasing
- State: Waiting / CrashLoopBackOff
- Last State: Terminated
- Exit Code
- Reason: Error or OOMKilled
- Back-off restarting failed container
- Failed liveness probe
- Application stack trace in logs

Safe Verification Commands:
kubectl get pod POD -n NAMESPACE -o wide
kubectl describe pod POD -n NAMESPACE
kubectl logs POD -n NAMESPACE --previous --tail=50
kubectl get events -n NAMESPACE --sort-by=.lastTimestamp

Suggested Fix:
- If logs show app error, fix application/config issue.
- If env variable is missing, verify Deployment env section.
- If Secret/ConfigMap missing, verify it exists.
- If OOMKilled, increase memory limit after confirming usage.
- If probe failure, validate liveness/readiness probe path and port.
- If caused by new image, review recent image tag change.

Risk Level:
High if happening in production and pod has no healthy replicas.
Medium if multiple replicas are available.
Low if it is a non-critical test pod.
