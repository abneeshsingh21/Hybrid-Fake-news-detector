"""
Generate 1000 sample news articles for testing the Hybrid Fake News Detector
Extracts 500 REAL and 500 FAKE articles from the training datasets
"""
import pandas as pd
import random
import json

def generate_test_samples():
    print("📰 Generating 1000 Test Samples for Hybrid Fake News Detector\n")
    
    # Load datasets
    print("Loading datasets...")
    try:
        real_df = pd.read_csv('data_new/True.csv')
        fake_df = pd.read_csv('data_new/Fake.csv')
        print(f"✓ Loaded {len(real_df)} REAL articles")
        print(f"✓ Loaded {len(fake_df)} FAKE articles\n")
    except Exception as e:
        print(f"❌ Error loading datasets: {e}")
        return
    
    # Sample 500 from each
    print("Sampling articles...")
    real_sample = real_df.sample(n=500, random_state=42)
    fake_sample = fake_df.sample(n=500, random_state=42)
    
    # Prepare test samples
    test_samples = []
    
    # Add REAL articles
    for idx, row in real_sample.iterrows():
        if 'text' in row and pd.notna(row['text']):
            text = str(row['text'])
        elif 'title' in row and pd.notna(row['title']):
            text = str(row['title'])
            if 'subject' in row and pd.notna(row['subject']):
                text += " " + str(row['subject'])
        else:
            continue
            
        test_samples.append({
            'id': len(test_samples) + 1,
            'text': text[:2000],  # Limit to 2000 chars for efficiency
            'actual_label': 'REAL',
            'source': 'ISOT_Real'
        })
    
    # Add FAKE articles
    for idx, row in fake_sample.iterrows():
        if 'text' in row and pd.notna(row['text']):
            text = str(row['text'])
        elif 'title' in row and pd.notna(row['title']):
            text = str(row['title'])
            if 'subject' in row and pd.notna(row['subject']):
                text += " " + str(row['subject'])
        else:
            continue
            
        test_samples.append({
            'id': len(test_samples) + 1,
            'text': text[:2000],
            'actual_label': 'FAKE',
            'source': 'ISOT_Fake'
        })
    
    # Shuffle the samples
    random.seed(42)
    random.shuffle(test_samples)
    
    # Renumber IDs after shuffle
    for idx, sample in enumerate(test_samples, 1):
        sample['id'] = idx
    
    print(f"✓ Generated {len(test_samples)} test samples\n")
    
    # Save to CSV
    csv_file = 'test_samples_1000.csv'
    df = pd.DataFrame(test_samples)
    df.to_csv(csv_file, index=False)
    print(f"✅ Saved CSV: {csv_file}")
    print(f"   Columns: id, text, actual_label, source")
    print(f"   Size: {len(df)} rows\n")
    
    # Save to JSON
    json_file = 'test_samples_1000.json'
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(test_samples, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved JSON: {json_file}")
    
    # Generate statistics
    print(f"\n📊 Test Sample Statistics:")
    print(f"   Total Samples: {len(test_samples)}")
    print(f"   REAL Articles: {sum(1 for s in test_samples if s['actual_label'] == 'REAL')}")
    print(f"   FAKE Articles: {sum(1 for s in test_samples if s['actual_label'] == 'FAKE')}")
    
    # Show first 5 samples
    print(f"\n📝 First 5 Samples:")
    for i, sample in enumerate(test_samples[:5], 1):
        print(f"\n{i}. ID: {sample['id']} | Label: {sample['actual_label']}")
        print(f"   Text: {sample['text'][:150]}...")
    
    print(f"\n✅ Generation Complete!")
    print(f"\nUsage:")
    print(f"1. Upload {csv_file} to the Streamlit app's 'Bulk Analysis' tab")
    print(f"2. Or use the JSON file for API testing")
    print(f"3. Compare 'predicted_label' with 'actual_label' for accuracy")

if __name__ == "__main__":
    generate_test_samples()
