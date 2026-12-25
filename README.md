# Aeen-Chatbot
Aeen – Persian Regulatory Question Answering Chatbot

Aeen (آیین) is an AI-powered Persian question-answering chatbot designed to help users understand and retrieve information from Ketab-e Rahnamoon, a collection of Persian regulations and guidelines.

The project aims to make regulatory information more accessible through natural language interaction. Instead of manually searching through lengthy documents, users can submit their questions in Persian and receive relevant answers based on the information available in the knowledge base.

Key Features

Persian Language Support: Designed specifically for processing and understanding Persian text.

Semantic Search: Uses vector embeddings to retrieve contextually relevant information based on the meaning of user queries rather than relying solely on keyword matching.

AI-Powered Question Answering: Integrates the ParsBERT language model to support Persian question-answering tasks.

Vector Database: Uses ChromaDB to store and retrieve document embeddings efficiently.

Text Preprocessing: Incorporates Hazm for Persian text normalization and linguistic preprocessing.

REST API: Provides a FastAPI-based backend with an endpoint for processing user questions.

Right-to-Left Interface: Includes a Persian-oriented user interface designed with RTL support.
