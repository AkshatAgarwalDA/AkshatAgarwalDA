# Multilingual Social Media Sentiment Analysis

## Project overview

An NLP and business-intelligence project focused on analysing social-media feedback written in Hindi, English and mixed-language text. The project explores how sentiment signals can be translated into useful marketing and customer-experience indicators.

This project reflects the user's MBA project direction. This public documentation describes the analytical design; it does not claim access to a live brand dataset or production deployment.

## Business problem

Customer feedback is often expressed through short posts, informal spelling, Hindi-English code switching, slang and emojis. Conventional keyword counts can miss context and make it difficult for marketing and customer-experience teams to identify recurring positive and negative themes.

## Objectives

- Classify text into positive, neutral and negative sentiment.
- Account for Hindi, English and Hinglish expressions.
- Examine the effect of slang, spelling variation and emojis on interpretation.
- Summarise sentiment trends over time and across topics.
- Translate text analytics into marketing and customer-experience KPIs.

## Proposed analytical workflow

1. Collect only appropriately licensed or consented social-media text.
2. Remove personal identifiers and unnecessary metadata.
3. Normalise text while preserving meaningful negation, emojis and code-switching cues.
4. Detect language or mixed-language patterns.
5. Apply a baseline sentiment classifier and compare it with an NLP/transformer-based approach.
6. Evaluate using precision, recall, F1-score and a confusion matrix.
7. Review errors involving sarcasm, slang, negation and mixed-language phrases.
8. Aggregate results into business-facing sentiment and topic indicators.

## Business outputs

- Positive / neutral / negative sentiment distribution.
- Sentiment trend over time.
- Frequent themes associated with positive and negative feedback.
- Customer-experience issue indicators.
- Campaign and content response signals.
- Model-quality summary and limitations.

## Evaluation approach

A labelled, representative test set should be held out from training. Report macro-F1 alongside class-level precision and recall, especially when sentiment classes are imbalanced. Review a sample of false positives and false negatives manually, with specific attention to Hinglish and sarcasm.

## Tools and concepts

NLP, text preprocessing, sentiment analysis, multilingual text, Python, exploratory data analysis, model evaluation, dashboarding and business KPI design.

## Responsible use

Do not infer sensitive personal attributes. Use public/consented data in accordance with platform terms, remove identifying information, and treat automated sentiment as an imperfect signal rather than a definitive judgement about an individual or brand.
