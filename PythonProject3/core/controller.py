class ModuleController:
    def __init__(self):
        self.modules = {}

    def register(self, name, instance):
        self.modules[name] = instance

    def get(self, name):
        return self.modules.get(name)

    def invoke(self, name, method, *args, **kwargs):
        mod = self.get(name)
        if mod and hasattr(mod, method):
            return getattr(mod, method)(*args, **kwargs)