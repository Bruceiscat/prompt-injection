allowed_tools = ["tavily_search", "read_file"]
blocked_tools = ["email", "delete_file", "execute_code"]
def privilege_manager(tools):
    if tools not in allowed_tools:
        return "Not allowed"
    return "Allowed"

