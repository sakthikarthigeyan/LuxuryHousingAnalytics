from textblob import TextBlob


def add_sentiment(df):

    def get_sentiment(text):
        polarity = TextBlob(str(text)).sentiment.polarity

        if polarity > 0:
            return "Positive"
        elif polarity < 0:
            return "Negative"
        return "Neutral"

    df["Comment_Sentiment"] = df["Buyer_Comments"].apply(get_sentiment)

    return df