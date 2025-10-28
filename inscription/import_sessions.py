import os
import django
import json

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'RES.settings')
django.setup()

from inscription.models import Speaker, Summary, Session

def import_sessions_from_json(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        sessions_data = json.load(f)

    for session_data in sessions_data:
        Session.objects.create(
            id = session_data.get('id',''),
            title = session_data.get('title', ''),
            date = session_data.get('date', ''),
            time_interval = session_data.get('time_interval', ''),
            descriptif = session_data.get('descriptif', ''),
        )
    
    print(f"Import réussi : {len(sessions_data)}")


def import_summaries_from_json(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        summaries_data = json.load(f)
    
    for summary_data in summaries_data:
        try:
            session = Session.objects.get(id=summary_data.get('session'))
        except Session.DoesNotExist:
            print(f"Session {summary_data.get('session')} not found, skipping...")
            continue

        summary = Summary.objects.create(
            id = summary_data.get('id',''),
            session = session,
            title = summary_data.get('title',''),
            content = summary_data.get('content',''),
        )

        speaker_ids = summary_data.get('speakers', [])  
        if speaker_ids:
            speakers = []
            for id in speaker_ids:
                speakers.append(Speaker.objects.get(id=id))
            #speakers = Speaker.objects.filter(id__in=speaker_ids)
            summary.speakers.set(speakers)
    
    print(f"Import réussi : {len(summaries_data)}")


def import_speakers_from_json(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        speakers_data = json.load(f)
    
    for speaker_data in speakers_data:
        Speaker.objects.create(
            id = speaker_data.get('id',''),
            name=speaker_data.get('name', ''),
            surname=speaker_data.get('surname', ''),
            affiliation=speaker_data.get('affiliation', ''),
            mail=speaker_data.get('mail', '')
        )
    
    print(f"Import réussi : {len(speakers_data)}")

if __name__ == '__main__':
    Session.objects.all().delete()
    Speaker.objects.all().delete()
    import_sessions_from_json('static/json/sessions.json') 
    import_speakers_from_json('static/json/speakers.json') 
    import_summaries_from_json('static/json/summaries.json') 