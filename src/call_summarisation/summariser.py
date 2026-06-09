import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)


def summarise_transcript(transcript: str) -> str:
    # completion = chat(
    #     model="~openai/gpt-latest",
    #     messages=[
    #         {
    #             "role": "user",
    #             "content": "Summarise the following call transcript:\n\n" + transcript,
    #         }
    #     ]
    # )
    
    # print(completion)
    print(prompt(transcript))


def add_user_message(messages, text):
    messages.append({
        "role": "user",
        "content": text
    })


def chat(messages, model, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }

    response = client.chat.completions.create(**params)
    return response.choices[0].message.content


def prompt(transcript, prompt_inputs_spec={}):
    example_prompt_inputs = ""
    for key, value in prompt_inputs_spec.items():
        val = value.replace("\n", "\\n")
        example_prompt_inputs += f'"{key}": "EXAMPLE_VALUE", // {val}\n'


    prompt = f"""
    You generate structured summaries from insurance calls. Given a transcript of a call, you produce a structured summary in the following format, adhering to the specified rules.

    Output Format:
    <output_format>
    Caller: [Name if known], [relationship to claim], [direction]

    Subject:
    [One-line description of what the call was about]

    Executive Summary:
    [Paragraph explaining what happened on the call and why]
    - [Key detail or fact from the call]
    - [Key detail or fact from the call]
    - [Additional details as needed]

    Next Steps:
    [COMPANY_NAME]: [Action to be taken by the company]
    Other: [Action to be taken by other parties, or "None"]
    </output_format>

    Conditional Output sections:
    <conditional_output_sections>
    Liability Summary:
    [Only if liability was discussed]

    Negotiation Summary:
    [Only if negotiation occurred]

    Vehicle Damage:
    Vehicle Status: [Status]
    Towage: [Details or "None"]
    Car hire: [Details or "None"]

    Injury:
    Treatment: [Details of injury discussion]

    Property:
    [Details of property damage discussion]
    </conditional_output_sections>
    
    Format Rules
    <format_rules>
    Caller line: Include relationship (policyholder, third party representative, solicitor, family member, etc.) and call direction (inbound/outbound)
    Subject: Single line, concise description
    Executive Summary: Opening paragraph plus bullet points for key details
    Next Steps: Always include company action and "Other" (use "None" if no action required)
    Conditional sections: Only include if that topic was actually discussed on the call
    Character limit: Total summary must be ≤ 1,500 characters
    </format_rules>

    Transcript:
    <transcript>
    {transcript}
    </transcript>
    """

    messages = []
    add_user_message(messages, prompt)
    text = chat(
        messages,
        model="~openai/gpt-latest",
        temperature=0.7,
    )

    return text