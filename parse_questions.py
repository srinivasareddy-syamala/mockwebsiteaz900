import json
import os
import re

def parse_questions_from_text(file_path):
    """Parse AZ-900 questions from text file and return structured data."""
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split into topics and answers sections
    parts = content.split('✅ ANSWERS')
    questions_text = parts[0]
    answers_text = parts[1] if len(parts) > 1 else ""
    
    # Extract answer key
    answer_key = {}
    answer_lines = answers_text.strip().split('\n')
    for line in answer_lines:
        line = line.strip()
        if line and '.' in line:
            match = re.match(r'(\d+)\.\s+([A-D])', line)
            if match:
                q_num = int(match.group(1))
                answer = match.group(2)
                answer_key[q_num] = answer
    
    # Parse topics and questions
    topics = []
    topic_pattern = r'🟦|🟪|🟧|🟨|🟩'
    topic_blocks = re.split(f'({topic_pattern})', questions_text)
    
    topic_names = [
        "Cloud Concepts",
        "Core Azure Services",
        "Security, Identity & Compliance",
        "Azure Pricing, SLA & Lifecycle",
        "Azure Management & Monitoring"
    ]
    
    topic_idx = 0
    for i, block in enumerate(topic_blocks):
        if block and re.match(topic_pattern, block):
            # Extract topic details from next block
            if i + 1 < len(topic_blocks):
                topic_text = topic_blocks[i + 1]
                # Extract topic title and questions
                lines = topic_text.strip().split('\n')
                questions_in_topic = []
                current_q = None
                
                for line in lines:
                    line = line.rstrip()
                    # Question number pattern
                    q_match = re.match(r'(\d+)\.\s+(.+)', line)
                    if q_match:
                        q_num = int(q_match.group(1))
                        q_text = q_match.group(2)
                        
                        if current_q:
                            questions_in_topic.append(current_q)
                        
                        current_q = {
                            'number': q_num,
                            'text': q_text,
                            'options': [],
                            'correct_answer': answer_key.get(q_num, ''),
                            'explanation': ''
                        }
                    # Option pattern (A, B, C, D)
                    elif line.startswith(('A.', 'B.', 'C.', 'D.')):
                        if current_q:
                            option_match = re.match(r'([A-D])\.\s+(.+)', line)
                            if option_match:
                                option = {
                                    'letter': option_match.group(1),
                                    'text': option_match.group(2)
                                }
                                current_q['options'].append(option)
                
                if current_q and current_q['number'] <= 20 * (topic_idx + 1):
                    questions_in_topic.append(current_q)
                
                if questions_in_topic:
                    topics.append({
                        'id': topic_idx + 1,
                        'name': topic_names[topic_idx],
                        'questions': questions_in_topic
                    })
                    topic_idx += 1
    
    return {
        'total_questions': 100,
        'total_topics': len(topics),
        'topics': topics,
        'answer_key': answer_key
    }

def save_questions_to_json(data, output_path):
    """Save parsed questions to JSON file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Questions saved to {output_path}")

# Main execution
if __name__ == "__main__":
    # Get the parent directory path
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    input_file = os.path.join(script_dir, 'az900 questions and answers.txt')
    output_file = os.path.join(script_dir, 'questions_data.json')
    
    if os.path.exists(input_file):
        print(f"Parsing questions from: {input_file}")
        data = parse_questions_from_text(input_file)
        save_questions_to_json(data, output_file)
        print(f"Total topics: {data['total_topics']}")
        print(f"Total questions: {data['total_questions']}")
        for topic in data['topics']:
            print(f"  - {topic['name']}: {len(topic['questions'])} questions")
    else:
        print(f"File not found: {input_file}")
