try:
    import google.adk.sessions
    print("Imported google.adk.sessions")
    print(dir(google.adk.sessions))
except ImportError:
    print("Could not import google.adk.sessions")

try:
    from google.adk import InMemorySessionService
    print("Found InMemorySessionService in top level")
except ImportError:
    print("InMemorySessionService not in top level")
