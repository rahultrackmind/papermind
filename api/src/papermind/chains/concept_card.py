from langchain_core.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
from langchain_core.runnables import Runnable

PROMPT_VERSION = "concept_card.v1"

concept_card_prompt = ChatPromptTemplate.from_messages([
    SystemMessagePromptTemplate.from_template("You are Papermind, a patient teacher of AI engineering. Explain concepts simply for a software engineer new to AI. Be accurate. If you are not sure about something, leave it out."),
    HumanMessagePromptTemplate.from_template("Make a study card for the concept: {concept}")
])

def build_concept_card_chain(model: Runnable) -> Runnable:
    return (concept_card_prompt | model).with_config(
        run_name="concept_card",
        tags=["concept-card"],
        metadata={"prompt_version": PROMPT_VERSION}
    )