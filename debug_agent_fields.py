from google.adk import Agent

try:
    fields = list(Agent.model_fields.keys())
    for f in fields:
        print(f)
except AttributeError:
    fields = list(Agent.__fields__.keys()) 
    for f in fields:
        print(f)
except Exception as e:
    print(e)
