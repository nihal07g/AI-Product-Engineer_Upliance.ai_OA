from google.adk import Runner
import inspect

try:
    sig = inspect.signature(Runner.run)
    print(list(sig.parameters.keys()))
except Exception as e:
    print(e)
