import google.adk
import inspect

# Recursive search for 'Session' or 'Service'
def find_session_classes(module, visited=None):
    if visited is None:
        visited = set()
    if module in visited:
        return
    visited.add(module)
    
    for name, obj in inspect.getmembers(module):
        if 'Session' in name or 'Service' in name:
            if inspect.isclass(obj):
                print(f"Found Class: {name} in {module.__name__}")
        
        if inspect.ismodule(obj) and obj.__name__.startswith('google.adk'):
            find_session_classes(obj, visited)

find_session_classes(google.adk)
