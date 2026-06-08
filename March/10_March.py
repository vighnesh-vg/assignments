"""
Assignment copied from: 10_March.pdf

10/03/2026
Assignment Name: Spam Classifier Thinking
Description: Design a spam detection system: features, data needed, possible
mistakes.

Features
To detect spam messages, the system can analyze different features such as:
• Presence of suspicious words like "free", "win", "offer", "urgent".
• Number of links or URLs in the message.
• Excessive use of capital letters or special characters.
• Sender information (unknown or suspicious email address).
• Message length and frequency of repeated words.

Data Needed
To train a spam detection system, the following data is required:
• A dataset of emails or messages labeled as spam or not spam.
• Text content of messages.
• Sender details and message metadata.
• A large number of examples to help the model learn patterns.

Possible Mistakes
• False Positive: A normal message is wrongly classified as spam.
• False Negative: A spam message is classified as normal.
• Changing spam patterns: Spammers constantly change wording to bypass filters.
• Imbalanced data: If the dataset contains too many normal messages and few spam
messages, the model may not learn spam patterns well.
"""


# This assignment is theory/written work, so the PDF content is preserved above.
def main():
    pass


if __name__ == "__main__":
    main()
