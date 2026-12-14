from google import genai

client = genai.Client()

interaction = client.interactions.create(
    mode = "gemini-3.6-flas",
    input = "Explain machine learning in one simple sentence."
)

print(interaction.output_text)