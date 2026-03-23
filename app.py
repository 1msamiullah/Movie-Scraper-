from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from concurrent.futures import ThreadPoolExecutor
import urllib.parse

app = Flask(__name__)
CORS(app) # Is se aapki website is engine se connect ho sakegi

# 11 Websites ki list
SITES = [
    {'name': 'MoviesMod', 'domain': 'moviesmod.blue'},
    {'name': 'HDHub4u', 'domain': 'new5.hdhub4u.fo'},
    {'name': 'KatmovieHD', 'domain': 'katmoviehd.pictures'},
    {'name': 'VegaMovies', 'domain': 'vegamovies.vodka'},
    {'name': 'MoviesDrive', 'domain': 'new1.moviesdrives.my'},
    {'name': 'HindMovie', 'domain': 'hindmovie.ltd'},
    {'name': 'Moviesflix', 'domain': 'themoviesflix.camp'},
    {'name': 'Worldfree4u', 'domain': 'worldfree4u.diy'},
    {'name': 'MoviesLeech', 'domain': 'moviesleech.link'},
    {'name': 'Bolly4u', 'domain': 'bolly4u.coffee'},
    {'name': 'FilmFly', 'domain': '1filmyfly.topof'}
]

def check_site(site, movie_name):
    search_url = f"https://{site['domain']}/?s={urllib.parse.quote(movie_name)}"
    try:
        # Browser ki tarah request bhejna taaki block na ho
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(search_url, headers=headers, timeout=7, verify=False)
        
        if response.status_code == 200:
            html = response.text.lower()
            # Check: Kya movie ka naam aur "download" word page par hai?
            if movie_name.lower() in html and any(q in html for q in ['720p', '1080p', '4k', 'download']):
                return {'name': site['name'], 'url': search_url}
    except:
        return None

@app.route('/search', methods=['GET'])
def search():
    movie = request.args.get('movie', '')
    if not movie:
        return jsonify({'available': []})

    # Sab sites ko EK SAATH check karna (Fast Speed)
    with ThreadPoolExecutor(max_workers=11) as executor:
        results = list(executor.map(lambda s: check_site(s, movie), SITES))
    
    # Sirf wo sites rakhna jahan movie mili
    available = [r for r in results if r is not None]
    return jsonify({'available': available})

if __name__ == '__main__':
    app.run()
