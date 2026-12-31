"""python3 shorts/publicar.py ids…  → copia los mp4 a youopen/publicar/shorts/ y escribe metricool.json con título, descripción, fecha y video relacionado."""
import json, os, shutil, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = '../youopen/publicar/shorts'; os.makedirs(D, exist_ok=True)
LARGO = {'ep01': 'POV: You Open an Ice Cream Shop With $60,000', 'ep02': 'POV: You Open a Food Truck With $75,000', 'ep03': 'POV: You Buy a $440,000 Laundromat. Then the Machines Start Dying', 'ep04': 'POV: You Open a Gym With $100,000. Pray Nobody Shows Up', 'ep05': 'POV: Your Boss Gave Your Job to His Son. So You Opened a Coffee Shop Across the Street', 'ep06': 'POV: Your Boss Laughed When You Quit. So You Started a Cleaning Business With $500'}
TXT = {'ep01': 'One year of an ice cream shop, every real dollar.', 'ep02': 'One year of a food truck in Austin, Texas, every real dollar.', 'ep03': 'One year of a laundromat in Columbus, Ohio, every real dollar.', 'ep04': 'One year of a neighborhood gym in Milwaukee, Wisconsin, every dollar.', 'ep05': 'One year of a coffee shop in Pittsburgh, Pennsylvania, every dollar.', 'ep06': 'One year of a house cleaning business in Louisville, Kentucky, every dollar.'}
TAG = {'ep01': ['ice cream shop', 'ice cream business'], 'ep02': ['food truck', 'food truck business'], 'ep03': ['laundromat', 'laundromat business'], 'ep04': ['gym', 'gym business'], 'ep05': ['coffee shop', 'coffee shop business'], 'ep06': ['cleaning business', 'house cleaner']}
M = {  # id: (fecha, título, frase)
 'ep01_s1': ('2026-12-22T20:00:00', 'You Saved $4,000 on a Used Freezer. Then August Came.', 'The used dipping cabinet was a bargain. Until the hottest Saturday of the year.'),
 'ep01_s5': ('2026-12-23T13:00:00', 'The $150 Mistake in the Hand Sink', 'The health inspector never calls first.'),
 'ep02_s1': ('2026-12-24T13:00:00', 'The Fire Inspector Only Needed 4 Minutes', "Your food truck can't sell a taco until she says yes."),
 'ep01_s4': ('2026-12-24T20:00:00', '$40,000 Cash for Your Shop. Would You Sell?', '1 for yes, 2 for no.'),
 'ep02_s4': ('2026-12-25T13:00:00', "104°F Outside. Then the Food Truck's AC Died.", 'Rosa only asked for one thing.'),
 'ep01_s3': ('2026-12-25T20:00:00', 'What an Ice Cream Shop Pays in January', "The freezers don't care that nobody's buying."),
 'ep02_s3': ('2026-12-26T13:00:00', 'You Paid $341 to Make Less Money', 'The food truck rally looked like easy money.'),
 'ep01_s2': ('2026-12-26T20:00:00', 'The 23¢ Nobody Tells Shop Owners About', 'Every card tap takes a bite out of the cone.'),
 'ep02_s2': ('2026-12-27T13:00:00', 'Where Your Food Truck Sleeps Costs $12,000 a Year', "In Austin, this truck can't just park in your driveway."),
}
sys.path.insert(0, 'shorts'); from datos import SHORTS   # desde EP03, título, texto, tags y fecha viven en datos.py
M.update({k: (v['fecha'], v['titulo'], v['texto']) for k, v in SHORTS.items() if 'fecha' in v})
B = 'https://media.githubusercontent.com/media/casasmaximiliano/EleganceWall/claude/animated-finance-character-wnsq3f/estudio-moni/youopen/publicar/shorts/'
if __name__ == '__main__':
    J = {}
    for s, (f, t, x) in M.items():
        ep = s[:4]; assert len(t) <= 100
        J[s] = {'relacionado': LARGO[ep], 'info': {'autoPublish': True, 'draft': False, 'media': [B + s + '.mp4'], 'providers': [{'network': 'youtube'}], 'publicationDate': {'dateTime': f, 'timezone': 'America/Argentina/Cordoba'},
          'text': f'{x}\n\n{TXT[ep]} Full story on the channel: "{LARGO[ep]}". Sources are in that video\'s description.\n\nIllustrative story. Educational content, not financial advice.\n\n#shorts #smallbusiness #POV',
          'youtubeData': {'title': t, 'type': 'short', 'privacy': 'public', 'tags': TAG[ep] + SHORTS[s].get('tags', []) + ['small business', 'POV', 'startup costs', 'you open a business'], 'category': 'EDUCATION', 'madeForKids': False, 'isAiGeneratedContent': False}}}
    for s in sys.argv[1:]: shutil.copy(f'out/shorts/{s}/{s}.mp4', D)
    json.dump(J, open(D + '/metricool.json', 'w'), ensure_ascii=False, indent=1)
