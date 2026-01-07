from google.adk import Agent
import inspect

print("Inspecting Agent class...")
try:
    sig = inspect.signature(Agent)
    print(f"Signature: {sig}")
    params = list(sig.parameters.keys())
    print(f"Parameters: {params}")
except Exception as e:
    print(f"Could not inspect signature: {e}")

# Also check docstring
print("\nDocstring:")
print(Agent.__doc__)
