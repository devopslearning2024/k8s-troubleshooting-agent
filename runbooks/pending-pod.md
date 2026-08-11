Issue: Pod Pending

Meaning:
The pod has been accepted by Kubernetes but cannot be scheduled onto a node.

Common Causes:
1. Insufficient CPU on nodes
2. Insufficient Memory on nodes
3. Node selector mismatch
4. Taints and tolerations issue
5. PVC not bound
6. Node affinity issue
7. Resource quota exceeded
8. Cluster autoscaler not scaling
9. Node group at maximum capacity

What to Check:
kubectl get pod POD -n NAMESPACE
kubectl describe pod POD -n NAMESPACE
kubectl get nodes
kubectl top nodes
kubectl get pvc -n NAMESPACE

Important Evidence:
- FailedScheduling
- Insufficient cpu
- Insufficient memory
- No nodes available
- Node(s) had taint
- PVC Pending
- Node affinity mismatch
- Resource quota exceeded

Safe Verification Commands:
kubectl describe pod POD -n NAMESPACE
kubectl get nodes
kubectl top nodes
kubectl get pvc -n NAMESPACE
kubectl describe pvc PVC_NAME -n NAMESPACE
kubectl get resourcequota -n NAMESPACE

Suggested Fix:
- Verify available node resources.
- Verify resource requests are realistic.
- Check taints and tolerations.
- Check node selector and affinity configuration.
- Verify PVC is bound successfully.
- Review namespace resource quotas.
- Verify autoscaler status if enabled.

Common Production Scenarios:
Scenario 1:
Deployment requests:
CPU: 4 cores
Memory: 8Gi

But all nodes only have:
CPU available: 1 core
Memory available: 2Gi

Result:
FailedScheduling

Scenario 2:
PVC stuck in Pending

Result:
Pod cannot start until storage is attached.

Scenario 3:
Dedicated node pool has taints

Result:
Pod remains Pending because it lacks tolerations.

Risk Level:
High if application deployment is blocked.
Medium if only a few pods are affected.
Low if workload is non-production.
