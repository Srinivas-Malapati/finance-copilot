def format_user_profile(user_data: dict) -> str:
    """
    Convert user data into a natural language financial summary.
    """
    income = user_data.get("Income", 0)
    rent = user_data.get("Rent", 0)
    groceries = user_data.get("Groceries", 0)
    insurance = user_data.get("Insurance", 0)
    transport = user_data.get("Transport", 0)
    utilities = user_data.get("Utilities", 0)
    disposable = user_data.get("Disposable_Income", 0)
    desired_savings = user_data.get("Desired_Savings", 0)

    return (
        f"This user earns ${income:,.2f} per year. They spend ${rent:,.2f} on rent, "
        f"${groceries:,.2f} on groceries, ${insurance:,.2f} on insurance, "
        f"${utilities:,.2f} on utilities, and ${transport:,.2f} on transport. "
        f"Their disposable income is ${disposable:,.2f}, and they aim to save "
        f"${desired_savings:,.2f} this year."
    )
