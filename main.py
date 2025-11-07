import pandas as pd
import os

def generate_keywords(products, keywords):
    """
    Generates keyword combinations from product and keyword lists.
    """
    keywords_list = []
    
    for product in products:
        for word in keywords:
            keywords_list.append([product, product + ' ' + word])
            keywords_list.append([product, word + ' ' + product])
            
    return keywords_list

def create_dataframe(keywords_list):
    """
    Creates the final DataFrame with all required columns.
    """
    keywords_df = pd.DataFrame(keywords_list, columns=['Ad Group', 'Keyword'])
    keywords_df['Campaign'] = 'SEM_Sofas'
    keywords_df['Criterion Type'] = 'Exact'
    
    return keywords_df

def save_to_csv(dataframe, folder, filename):
    """
    Saves the DataFrame to a CSV file inside the specified folder.
    """
    if not os.path.exists(folder):
        os.makedirs(folder)
        
    filepath = os.path.join(folder, filename)
    
    dataframe.to_csv(filepath, index=False)
    
    print(f"Successfully saved data to {filepath}")

def main():
    """
    Main function to run the keyword generation process.
    """
    print("Starting keyword generation...")
    
    products_list = ['sofas', 'convertible sofas', 'love seats', 'recliners', 'sofa beds']
    words_list = ['buy', 'price', 'discount', 'promotion', 'promo', 'shop']

    combined_keywords = generate_keywords(products_list, words_list)
    
    print(f"Generated {len(combined_keywords)} total keywords.")

    keywords_df = create_dataframe(combined_keywords)
    
    save_to_csv(keywords_df, "output", "keywords.csv")

    print("\nKeyword generation complete.")

if __name__ == "__main__":
    main()