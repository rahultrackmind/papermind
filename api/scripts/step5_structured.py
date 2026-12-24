import sys
from langchain_core.exceptions import OutputParserException
from pydantic import ValidationError
from papermind.chains import build_concept_card_chain, concept_card_prompt
from papermind.llm.gateway import local_model, structured_model
from papermind.schemas import ConceptCard
from papermind.observability import setup_tracing
setup_tracing()

concept = " ".join(sys.argv[1:]) or "embeddings"

schema = ConceptCard.model_json_schema()
for name, field in schema['properties'].items():
    print(f"{name:<22} {field.get('description', '')}")

chain = build_concept_card_chain(structured_model(ConceptCard))

try:
    card = chain.invoke({"concept": concept})
except (OutputParserException, ValidationError) as err:
    print("Contract broken after all protections:", err)
    raise SystemExit(1)
print(card.model_dump_json(indent=2))
print("type", type(card).__name__,"| difficulty:", card.difficulty)
raw_chain = concept_card_prompt | local_model().with_structured_output(ConceptCard, include_raw=True)
out = raw_chain.invoke({"concept": concept})
print("\nkeys:", list(out))
print("parsing_error:", out["parsing_error"])
print("tokens:", out["raw"].usage_metadata)