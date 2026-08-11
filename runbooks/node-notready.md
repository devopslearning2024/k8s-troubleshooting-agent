Issue: Node NotReady

Meaning:
A Kubernetes node is not healthy or not communicating properly with the control plane.

Common Causes:
1. Kubelet not running
2. Node network issue
3. Disk pressure
4. Memory pressure
5. CPU pressure
6. Container runtime issue
7. Node unreachable
8. CNI/plugin issue
9. Cloud provider node issue
10. Node was stopped/rebooted

What to Check:
kubectl get nodes
kubectl describe node NODE_NAME
kubectl get pods -A -o wide
kubectl get events -A --sort-by=.lastTimestamp

Important Evidence:
- Ready: False
- Ready: Unknown
- NodeStatusUnknown
- MemoryPressure
- DiskPressure
- PIDPressure
- NetworkUnavailable
- Kubelet stopped posting node status
- NodeNotReady
- Node unreachable

Safe Verification Commands:
kubectl get nodes -o wide
kubectl describe node NODE_NAME
kubectl get pods -A -o wide
kubectl get events -A --sort-by=.lastTimestamp
kubectl top nodes

Common Production Scenarios:

Scenario 1:
Node shows DiskPressure.

Result:
Pods may get evicted or fail to schedule.

Suggested Fix:
Free disk space, check image/container logs, and review node cleanup policy.

------------------------------------------------

Scenario 2:
Node shows MemoryPressure.

Result:
Pods may be evicted or become unstable.

Suggested Fix:
Check high-memory pods and review resource limits/requests.

------------------------------------------------

Scenario 3:
Node Ready status is Unknown.

Result:
Control plane cannot communicate with kubelet.

Suggested Fix:
Check node connectivity, kubelet, and cloud instance health.

------------------------------------------------

Scenario 4:
NetworkUnavailable is true.

Result:
Pods on that node may not communicate properly.

Suggested Fix:
Check CNI plugin pods, node networking, and cloud route/security rules.

Risk Level:
High:
Production workloads affected or many pods stuck/evicted.

Medium:
Only one worker node affected and replicas are running elsewhere.

Low:
Non-production/test node issue.
