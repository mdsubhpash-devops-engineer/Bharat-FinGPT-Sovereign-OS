import re
def redact_pii(text):
    text = re.sub(r'\d{12}', 'XXXX-XXXX-XXXX', text)
    return text
def retrieve_context(query):
    kb = {'loan': 'RBI Rule 4.2: Crop loan up to Rs 3 Lakh at 7% interest.', 'emi': 'EMI formula applied.', 'fraud': 'RBI Audit: Log Who, When, Why.'}
    for key in kb:
        if key in query.lower():
            return kb[key]
    return 'No policy found - Escalate to human officer.'
def answer(query):
    clean = redact_pii(query)
    ctx = retrieve_context(clean)
    return {'answer': ctx, 'citation': 'RBI_KB_v1'}
if __name__ == '__main__':
    print(answer('What is crop loan interest?'))
