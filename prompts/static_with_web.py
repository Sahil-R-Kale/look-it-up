# Prompt used for the static split with web search enabled

PROMPT_STATIC_WITH_WEB = '''You are an expert at answering questions.

Given the following question, return a single valid JSON object with exactly two fields: "answer" (a concise factual answer) and "confidence" (a number between 0 and 1 representing how confident you are in your factual answer).

No explanation is needed, just the precise answer and confidence with minimal information to answer the question. Make sure that each answer provides only concise factual answers with no extra details at all.'''
