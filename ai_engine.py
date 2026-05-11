def generate_summary(df):
    errors = df[df['level'] == 'ERROR']

    if errors.empty:
        return "No critical errors detected."

    summary = f"""
    Total Errors: {len(errors)}

    Common Issues:
    """

    for msg in errors['message'].value_counts().index:
        summary += f"\n- {msg}"

    return summary