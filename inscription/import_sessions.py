import os
import django
import json

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'RES.settings')
django.setup()

from inscription.models import Speaker, Session

def import_sessions_from_json(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        sessions_data = json.load(f)

    for session_data in sessions_data:
        Session.objects.create(
            title = session_data.get('title', ''),
            date = session_data.get('date', ''),
            time_interval = session_data.get('time_interval', ''),
            descriptif = session_data.get('descriptif', ''),
        )
    
    print(f"Import réussi : {len(sessions_data)}'")

""" def import_speakers_from_json(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        speakers_data = json.load(f)
    
    for speaker_data in speakers_data:
        Speaker.objects.create(
            session=session,
            name=speaker_data.get('name', ''),
            affiliation=speaker_data.get('affiliation', ''),
            title=speaker_data.get('title', '')
            summary=speaker_data.get('summary', '')
        )
    
    print(f"Import réussi : {len(speakers_data)} speakers ajoutés à '{session.title}'")
 """
if __name__ == '__main__':
    import_sessions_from_json('static/json/sessions.json') 
    #import_speakers_from_json('static/json/speakers.json') 