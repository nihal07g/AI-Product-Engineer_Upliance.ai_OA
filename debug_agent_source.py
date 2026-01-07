from google.adk import Agent
import inspect

try:
    print(inspect.getsource(Agent.__init__))
except Exception as e:
    print(e)
