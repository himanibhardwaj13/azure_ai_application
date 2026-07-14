import os, json

def create_agent(agent_name):
    # Create folders
    os.makedirs(f"{agent_name}/src/models", exist_ok=True)
    os.makedirs(f"{agent_name}/src/services", exist_ok=True)
    os.makedirs(f"{agent_name}/src/controllers", exist_ok=True)
    os.makedirs(f"{agent_name}/tests", exist_ok=True)

    # Create files
    for file in [
        f"{agent_name}/src/__init__.py",
        f"{agent_name}/src/main.py",

        f"{agent_name}/src/models/__init__.py",
        f"{agent_name}/src/models/agent_model.py",

        f"{agent_name}/src/services/__init__.py",
        f"{agent_name}/src/services/agent_service.py",

        f"{agent_name}/src/controllers/__init__.py",
        f"{agent_name}/src/controllers/agent_controller.py",

        f"{agent_name}/tests/__init__.py",
        f"{agent_name}/tests/test_agent.py",

        f"{agent_name}/requirements.txt",
        f"{agent_name}/function.json"
    ]:
        open(file, "w").close()

    # README.md
    readme_path = f"{agent_name}/README.md"
    readme_content = f"""# {agent_name.replace('-', ' ').title()}
## Description

## Responsibility

## Services Used

## API Endpoint

## Example Input
"""
    with open(readme_path, "w") as f:
        f.write(readme_content)

    # Update agents.json safely
    agents_file = "agents.json"
    if not os.path.exists(agents_file):
        with open(agents_file, "w") as f:
            json.dump({"agents": []}, f)

    with open(agents_file, "r+") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError:
            data = {"agents": []}

        data["agents"].append({
            "name": agent_name,
            "endpoint": f"/api/{agent_name}",
            "services": []
        })

        f.seek(0)
        json.dump(data, f, indent=2)
        f.truncate()

    print(f"✅ Agent {agent_name} created and registered.")

if __name__ == "__main__":
    agent_name = input("Enter agent name: ")
    create_agent(agent_name)
