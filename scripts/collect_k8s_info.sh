#!/bin/bash

NAMESPACE=$1
POD=$2

echo "===== POD STATUS ====="
kubectl get pod "$POD" -n "$NAMESPACE" -o wide

echo ""
echo "===== POD DESCRIBE ====="
kubectl describe pod "$POD" -n "$NAMESPACE"

echo ""
echo "===== POD LOGS ====="
kubectl logs "$POD" -n "$NAMESPACE" --tail=20

echo ""
echo "===== PREVIOUS POD LOGS ====="
kubectl logs "$POD" -n "$NAMESPACE" --previous --tail=20 2>/dev/null

echo ""
echo "===== POD RESOURCE USAGE ====="
kubectl top pod "$POD" -n "$NAMESPACE" 2>/dev/null

echo ""
echo "===== NAMESPACE EVENTS ====="
kubectl get events -n "$NAMESPACE" --sort-by=.lastTimestamp | tail -30

echo ""
echo "===== SERVICE LIST ====="
kubectl get svc -n "$NAMESPACE"

echo ""
echo "===== ENDPOINTS ====="
kubectl get endpoints -n "$NAMESPACE"
