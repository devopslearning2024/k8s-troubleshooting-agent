Issue: ImagePullBackOff

Meaning:
Kubernetes is unable to pull the container image from the registry.

Common Causes:
1. Wrong image name
2. Wrong image tag
3. Image not pushed to registry
4. Registry authentication issue
5. Missing imagePullSecret
6. ECR/GCR/ACR permission issue
7. Network issue from node to registry
8. Private registry certificate issue

What to Check:
kubectl get pod POD -n NAMESPACE
kubectl describe pod POD -n NAMESPACE
kubectl get events -n NAMESPACE --sort-by=.lastTimestamp

Important Evidence:
- ErrImagePull
- ImagePullBackOff
- Failed to pull image
- Manifest unknown
- Unauthorized
- Pull access denied
- Repository does not exist
- No basic auth credentials

Safe Verification Commands:
kubectl describe pod POD -n NAMESPACE
kubectl get events -n NAMESPACE --sort-by=.lastTimestamp
kubectl get secret -n NAMESPACE
kubectl get serviceaccount -n NAMESPACE -o yaml

Suggested Fix:
- Verify image name and tag in Deployment/Helm values.
- Confirm image exists in registry.
- Confirm Kubernetes has permission to pull the image.
- Check imagePullSecrets if using private registry.
- For ECR, verify node IAM role or IRSA permissions.
- For GCR/Artifact Registry, verify service account permission.
- For ACR, verify AKS identity or pull secret.

Risk Level:
High if production deployment is blocked.
Medium if only one service is affected.
Low if issue is in development namespace.
