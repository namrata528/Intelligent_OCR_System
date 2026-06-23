from modules.corrector import correct_ocr_text

sample_text = """
Narne : Sai
Pnone : 9876543210
Emall : sai@gmail.com
"""

result = correct_ocr_text(sample_text)

print("\nCorrected Text:\n")
print(result)