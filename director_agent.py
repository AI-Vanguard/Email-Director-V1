import asyncio
from droidrun import DroidAgent, DroidrunConfig, LLMProfile, AgentConfig

async def main():
    openrouter_profile = LLMProfile(
        provider="OpenRouter",
        model="mistralai/devstral-2512:free",
        steps=20,
    )

    config = DroidrunConfig(
        agent=AgentConfig(),
        llm_profiles={
            "codeact": openrouter_profile,
            "app_opener": openrouter_profile,
        }
    )

    agent = DroidAgent(
        goal="You are an Android automation agent operating on an emulator emulating a real device." \
            "Objective: Identify important unread emails and forward only relevant ones to a specified contact." \
            "- Start from the Android home screen."
            "- Open Gmail."
            "- Ensure the active inbox belongs to the Exchange account with the domain 'iitp.ac.in', not the Google account"
            "- Look for unread emails"
            "- For every unread email:"
            "   - Open the email"
            "   - Read the visible subject and body text."
            "   - Check if the content contains any of the following concepts:"
            "       'fees, dues, payment, commence, commencement, deadline, enrollment,        registration' or any of their variants"
            "   - If and only if a match is found:"
            "       - Forward the email content to the email address: theomaanshkaushal@gmail.com"
            "   - Do not forward the same email more than once."
            "   - If no relevant emails are found, take no action"
            "   - After processing up to 10 emails, stop completely. " \
            " If navigation fails, stop rather than guessing" \
            " DO not interact with other apps.",
        config=config,
    )

    result = await agent.run()

    print(f"Success: {result.success}")
    print(f"Reason: {result.reason}")
    print(f"Steps: {result.steps}")

if __name__ == "__main__":
    asyncio.run(main())
