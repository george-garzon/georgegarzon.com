from flask import Flask, render_template

app = Flask(__name__)

# --- Decorators Demo
def shout(func):
    def wrapper(*args, **kwargs):
        print("This is a decorator")
        return func(*args, **kwargs)
    return wrapper

@shout
def greet(name):
    return f'Hello {name}'

# --- Custom Classes Demo

class Projects:
    languages = ('python','php','react','html','css','js')
    def __init__(self, name, title):
        self.name = name
        self.title = title
        self.stack = None
        self.github = None
        self.description = None
        self._projects = []

    def skills(self,language):
        # if specific language is passed in return that one only.
        if language in self.languages:
            return f'I am knowledgeable in ' + str([language])
        else:
            # return all skilled languages
            return f'language not found in tuple. Here are the languages im experienced in' + str(self.languages)

    def projects(self, github, stack, description):
        self.github = github
        self.stack = stack
        self.description = description
        return self.github, self.stack, self.description

    def add_project(self, github, stack, description):
        """stack can be a list/tuple of tech strings"""
        item = {
            "github": github,
            "stack": tuple(stack),
            "description": description,
        }
        self._projects.append(item)
        return item  # return the one just added

    def all_projects(self):
        return list(self._projects)

    def remove_project(self, github):
        self._projects = [p for p in self._projects if p["github"] != github]
        return list(self._projects)


# --- Generators demo ---
def countdown(n):
    while n > 0:
        yield n
        n -= 1


@app.route("/")
def index():
    # Objects & data structures
    sample_list = [1,2,3,4,2,5,6,6,7,8,9,10]
    sample_set = set(sample_list)
    sample_tuple = ("george","garzon","kristen","miller")
    sample_dict = {"framework":"flask","year":2025}
    sample_dict2 = [{"framework":"flask","year":2025},{"framework":"react","year":2025}]
    types_demo = {
        "int": 42,
        "float": 3.14,
        "string": "string",
        "bool": True,
        "list": sample_list,
        "set": sample_set,
        "tuple": sample_tuple,
        "dict": sample_dict,
    }
    # Decorators
    greeting = greet("George Garzon")

    # Custom Class
    proj = Projects(name="George Garzon", title="Full Stack Developer")

    proj.add_project(
        github="https://github.com/you/cool-app",
        stack=("python", "flask", "js"),
        description="Small API with a tiny frontend"
    )
    proj.add_project(
        github="https://github.com/you/portfolio",
        stack=("react", "css", "html"),
        description="Personal site"
    )

    # Generators
    cd = list(countdown(5))
    squares_list = [n * n for n in range(5)]

    return render_template(
        "index.html",
        greeting=greeting,
        proj=proj,
        projects=proj.all_projects(),
        skills_python=proj.skills("python"),
        cd=cd,
        squares_list=squares_list,
        types_demo=types_demo,
    )

if __name__ == "__main__":
    app.run(debug=True)