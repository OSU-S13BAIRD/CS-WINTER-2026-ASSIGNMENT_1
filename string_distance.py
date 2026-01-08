# Author: Samuel Baird
# Assignment 1
# GitHub username: OSU_S13BAIRD
# Date: 01/07/2026
# Description: Function that calculates similarity between strings in a list and a target string using fuzzywuzzy

from fuzzywuzzy import fuzz

def string_distance(string_list, target_string):
    """
    Calculate similarity ratios between a list of strings and a target string.
    
    Args:
        string_list: A list of strings to compare
        target_string: The target string to compare against
        
    Returns:
        A dictionary with strings as keys and similarity scores as values
    """
    result = {}
    for string in string_list:
        similarity = fuzz.ratio(string, target_string)
        result[string] = similarity
    return result

if __name__ == "__main__":
    # Video codec technical terms
    codec_terms = [
        'motion compensation',
        'quantization parameter',
        'inter prediction',
        'intra prediction',
        'transform coding',
        'entropy coding',
        'deblocking filter',
        'reference frame buffer',
        'motion vector prediction'
    ]
    
    # Search queries for codec features
    search_queries = [
        'motion estimation algorithm',
        'quantization matrix',
        'temporal prediction',
        'spatial prediction methods'
    ]
    
    # Compare each search query against all codec terms
    for query in search_queries:
        print(f"\nSearch query: '{query}'")
        result = string_distance(codec_terms, query)
        
        # Sort by similarity score (highest first)
        sorted_results = sorted(result.items(), key=lambda x: x[1], reverse=True)
        
        print("Top matches:")
        for term, score in sorted_results[:3]:
            print(f"  Score {score}: {term}")
