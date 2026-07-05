from langchain_community.document_loaders import JSONLoader
import os
import streamlit as st
from langchain_core.documents import Document

# Define file_path
current_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(current_dir, "data", "properties")



def create_property_document(properties_data):
    documents=[]
    for prop in properties_data:
        rich_description = f"""Source: {prop.get('source', '')}
                Type: {prop.get('type','')}
                Bedrooms: {prop.get('beds','')}
                Bathrooms: {prop.get('baths','')}
                Area: {prop.get('area', '')}
                Price: {prop.get('price', '')}
                Location: {prop.get('location', '')}
                Features: {prop.get('features'), ''}
                Photos_url: {prop.get('photos_url', '')}
                Description: {prop['description', '']}"""
        
        doc = Document(
            page_content = rich_description,
            metadata={
                "source": prop.get("source", ""),
                "Type": prop.get("type", ""),
                "Bedrooms":prop.get("beds", ""),
                "bathrooms":prop.get("baths"),
                "Area":prop.get("area",""),
                "Price":prop.get("price", ""),
                "Location":prop.get("location",""),
                "photo_url": prop.get("photos_url")
            }
        )
        documents.append(doc)
    return documents