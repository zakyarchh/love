"""
zaky.py - Website Interaktif Pernyataan Perasaan
Dark Anime Romantic Horror Style
"""
from flask import Flask, request, jsonify
import random
import json
import time
from datetime import datetime
import threading

app = Flask(__name__)

# ==================== KONFIGURASI DATA ====================
class StoryData:
    """Data untuk semua dialog dan konfigurasi"""
    
    SCENES = {
        1: {
            "title": "Opening",
            "texts": [
                "Hai...",
                "Aku bikin ini bukan tanpa alasan.",
                "Aku udah mikir lama...",
                "Bulan-bulan ini...",
                "Tentang sesuatu yang penting."
            ],
            "button": "Lanjut"
        },
        2: {
            "title": "Build Up",
            "texts": [
                "Aku suka caramu ketawa...",
                "Aku suka caramu diam...",
                "Aku bahkan suka saat kamu cuek...",
                "Ada sesuatu tentang dirimu...",
                "Yang bikin aku terus mikir."
            ],
            "button": "Aku mau jujur"
        },
        3: {
            "title": "Tekanan Emosional",
            "texts": [
                "Aku takut kamu nolak...",
                "Tapi aku lebih takut kalau aku nggak pernah nyoba...",
                "Dunia terasa gelap tanpa kamu tau...",
                "Dan aku lelah menyembunyikannya."
            ],
            "button": "Lanjut"
        },
        4: {
            "title": "CONFESSION",
            "texts": ["Kamu mau nggak jadi pacar aku?"],
            "button": "Pilih jawabanmu..."
        }
    }
    
    DIALOG_POOL = [
        "Kamu boleh nolak... tapi aku tetap nunggu.",
        "YES itu kelihatan cocok buat kamu.",
        "Aku bikin ini sambil mikirin kamu.",
        "Kalau kamu sampai sini, berarti kamu peduli.",
        "Aku nggak maksa... aku berharap.",
        "Setiap hari aku nunggu...",
        "Kamu itu seperti mimpi yang tidak ingin aku bangun.",
        "Aku tahu ini gila... tapi perasaanku nyata.",
        "Hatiku berdebar setiap kali kamu dekat.",
        "Mungkin ini takdir... atau mungkin kegilaan.",
        "Tapi aku memilih untuk percaya.",
        "Dunia terasa lebih terang denganmu.",
        "Aku tidak meminta banyak... hanya kesempatan.",
        "Biarkan aku mencintaimu dengan caraku.",
        "Ini bukan paksaan... ini pengakuan.",
        "Aku akan tetap di sini... menunggu.",
        "Setiap detik tanpa jawabanmu terasa seperti abadi.",
        "Tapi aku sabar... untukmu.",
        "Kamu layak mendapatkan yang terbaik.",
        "Dan aku ingin menjadi yang terbaik untukmu.",
        "Bukan untuk mengikat... tapi untuk menyayangi.",
        "Jiwaku mencari jiwamu...",
        "Seperti bulan mencari laut.",
        "Ini mungkin terdengar berlebihan...",
        "Tapi perasaanku lebih besar dari kata-kata.",
        "Aku rela menunggu selamanya...",
        "Karena kamu berarti segalanya.",
        "Matahari terbit dan terbenam...",
        "Tapi perasaanku tetap sama.",
        "Aku tidak akan pernah menyerah.",
        "Tidak sampai kamu bahagia.",
        "Bahkan jika bahagiamu bukan denganku.",
        "Tapi izinkan aku berharap...",
        "Harapan kecil di sudut hatiku.",
        "Mungkin suatu hari...",
        "Kamu akan melihat apa yang aku lihat.",
        "Merasa apa yang aku rasakan.",
        "Sampai saat itu... aku menunggu.",
        "Dengan sabar... dengan harapan.",
        "Dengan cinta yang tak pernah padam."
    ]
    
    ENDINGS = {
        "quick": [
            "Wow! Kamu cepat sekali memutuskan!",
            "Aku sangat senang kamu memilih YES!",
            "Ini awal yang indah untuk kita.",
            "Terima kasih sudah memberikan kesempatan.",
            "Aku janji akan membuatmu bahagia! ❤️"
        ],
        "emotional": [
            "Akhirnya... setelah sekian lama menunggu.",
            "Air mataku hampir jatuh melihat pilihanmu.",
            "Kamu memilih YES... terima kasih.",
            "Perjalanan panjang ini akhirnya berbuah.",
            "Aku akan selalu mengingat hari ini.",
            "Hari di mana kamu memilih untuk memberikan harapan.",
            "Aku tidak akan mengecewakanmu.",
            "Ini adalah awal dari cerita kita yang sebenarnya.",
            "Dan aku tidak sabar untuk menulis setiap babnya bersamamu."
        ]
    }

# ==================== HTML TEMPLATE ====================
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Pesan Untukmu</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }}
        
        body {{
            background-color: #0a0a0a;
            color: #e0e0e0;
            min-height: 100vh;
            overflow-x: hidden;
            position: relative;
        }}
        
        /* Efek Noise Overlay */
        .noise-overlay {{
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 400 400' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='noiseFilter'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23noiseFilter)' opacity='0.15'/%3E%3C/svg%3E");
            opacity: 0.15;
            pointer-events: none;
            z-index: 1000;
        }}
        
        /* Efek Fog */
        .fog-container {{
            position: fixed;
            width: 100%;
            height: 100%;
            overflow: hidden;
            z-index: 1;
        }}
        
        .fog {{
            position: absolute;
            width: 300%;
            height: 300%;
            background: radial-gradient(ellipse at center, rgba(120, 0, 120, 0.1) 0%, rgba(0, 0, 0, 0) 70%);
            animation: fogMove 30s infinite linear;
        }}
        
        @keyframes fogMove {{
            0% {{ transform: translate(0, 0); }}
            100% {{ transform: translate(-50%, -50%); }}
        }}
        
        /* Container Utama */
        .container {{
            max-width: 800px;
            margin: 0 auto;
            padding: 20px;
            position: relative;
            z-index: 2;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            justify-content: center;
        }}
        
        /* Scene Container */
        .scene {{
            display: none;
            text-align: center;
            padding: 40px 20px;
            animation: fadeIn 1s ease;
        }}
        
        .scene.active {{
            display: block;
        }}
        
        /* Typing Effect */
        .typing-text {{
            font-size: 1.8rem;
            line-height: 1.6;
            margin-bottom: 40px;
            min-height: 200px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }}
        
        .typing-line {{
            margin: 15px 0;
            opacity: 0;
            transform: translateY(20px);
            animation: typingAppear 0.8s forwards;
        }}
        
        @keyframes typingAppear {{
            to {{
                opacity: 1;
                transform: translateY(0);
            }}
        }}
        
        /* Glitch Effect */
        .glitch {{
            position: relative;
            display: inline-block;
        }}
        
        .glitch::before,
        .glitch::after {{
            content: attr(data-text);
            position: absolute;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
        }}
        
        .glitch::before {{
            left: 2px;
            text-shadow: -1px 0 #ff00ff;
            clip: rect(44px, 450px, 56px, 0);
            animation: glitch-anim 5s infinite linear alternate-reverse;
        }}
        
        .glitch::after {{
            left: -2px;
            text-shadow: -1px 0 #00ffff;
            clip: rect(44px, 450px, 56px, 0);
            animation: glitch-anim2 5s infinite linear alternate-reverse;
        }}
        
        @keyframes glitch-anim {{
            0% {{ clip: rect(42px, 9999px, 99px, 0); }}
            5% {{ clip: rect(12px, 9999px, 34px, 0); }}
            10% {{ clip: rect(65px, 9999px, 89px, 0); }}
            15% {{ clip: rect(23px, 9999px, 67px, 0); }}
            20% {{ clip: rect(76px, 9999px, 99px, 0); }}
            100% {{ clip: rect(42px, 9999px, 99px, 0); }}
        }}
        
        @keyframes glitch-anim2 {{
            0% {{ clip: rect(65px, 9999px, 99px, 0); }}
            5% {{ clip: rect(32px, 9999px, 78px, 0); }}
            10% {{ clip: rect(12px, 9999px, 45px, 0); }}
            15% {{ clip: rect(87px, 9999px, 99px, 0); }}
            20% {{ clip: rect(43px, 9999px, 67px, 0); }}
            100% {{ clip: rect(65px, 9999px, 99px, 0); }}
        }}
        
        /* Tombol Utama */
        .main-button {{
            background: linear-gradient(45deg, #6a0dad, #8b0000);
            color: white;
            border: none;
            padding: 15px 40px;
            font-size: 1.2rem;
            border-radius: 30px;
            cursor: pointer;
            margin: 20px auto;
            display: block;
            position: relative;
            overflow: hidden;
            transition: all 0.3s ease;
            box-shadow: 0 0 20px rgba(138, 43, 226, 0.5);
            animation: pulse 2s infinite;
        }}
        
        .main-button:hover {{
            transform: scale(1.05);
            box-shadow: 0 0 30px rgba(138, 43, 226, 0.8);
        }}
        
        @keyframes pulse {{
            0%, 100% {{ box-shadow: 0 0 20px rgba(138, 43, 226, 0.5); }}
            50% {{ box-shadow: 0 0 30px rgba(138, 43, 226, 0.8); }}
        }}
        
        /* Container Pilihan */
        .choice-container {{
            display: none;
            flex-direction: column;
            align-items: center;
            gap: 20px;
            margin-top: 40px;
        }}
        
        .choice-container.active {{
            display: flex;
        }}
        
        /* Tombol YES */
        .yes-btn {{
            background: linear-gradient(45deg, #8b0000, #4b0082);
            color: white;
            border: 2px solid #ff00ff;
            padding: 15px 60px;
            font-size: 1.5rem;
            border-radius: 40px;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
            z-index: 10;
            box-shadow: 0 0 30px rgba(255, 0, 0, 0.5);
            font-weight: bold;
            letter-spacing: 2px;
        }}
        
        .yes-btn:hover {{
            animation: heartbeat 0.5s infinite;
            box-shadow: 0 0 50px rgba(255, 0, 0, 0.8);
        }}
        
        @keyframes heartbeat {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.1); }}
        }}
        
        /* Tombol NO */
        .no-btn {{
            background: linear-gradient(45deg, #333, #222);
            color: #aaa;
            border: 1px solid #666;
            padding: 10px 30px;
            font-size: 1rem;
            border-radius: 25px;
            cursor: pointer;
            transition: all 0.1s ease;
            position: absolute;
        }}
        
        /* Dialog Random */
        .random-dialog {{
            position: fixed;
            background: rgba(26, 0, 26, 0.9);
            border: 1px solid #8b008b;
            padding: 10px 20px;
            border-radius: 10px;
            font-size: 0.9rem;
            max-width: 300px;
            animation: floatUp 3s forwards;
            z-index: 100;
            box-shadow: 0 0 15px rgba(139, 0, 139, 0.5);
        }}
        
        @keyframes floatUp {{
            0% {{ opacity: 0; transform: translateY(0); }}
            10% {{ opacity: 1; }}
            90% {{ opacity: 1; }}
            100% {{ opacity: 0; transform: translateY(-100px); }}
        }}
        
        /* Ending Screen */
        .ending-screen {{
            display: none;
            text-align: center;
            padding: 40px 20px;
            animation: fadeIn 2s ease;
        }}
        
        .ending-screen.active {{
            display: block;
        }}
        
        .ending-text {{
            font-size: 2rem;
            margin: 30px 0;
            color: #ff69b4;
            text-shadow: 0 0 10px rgba(255, 105, 180, 0.5);
        }}
        
        /* Progress Bar */
        .progress-container {{
            width: 100%;
            height: 4px;
            background: rgba(255, 255, 255, 0.1);
            margin: 20px 0;
            border-radius: 2px;
            overflow: hidden;
        }}
        
        .progress-bar {{
            height: 100%;
            background: linear-gradient(90deg, #8b0000, #4b0082);
            width: 0%;
            transition: width 0.5s ease;
        }}
        
        /* Responsive */
        @media (max-width: 768px) {{
            .typing-text {{
                font-size: 1.4rem;
                min-height: 150px;
            }}
            
            .main-button {{
                padding: 12px 30px;
                font-size: 1.1rem;
            }}
            
            .yes-btn {{
                padding: 12px 40px;
                font-size: 1.3rem;
            }}
        }}
        
        /* Easter Egg */
        .easter-egg {{
            position: fixed;
            bottom: 20px;
            right: 20px;
            color: rgba(255, 255, 255, 0.1);
            font-size: 0.8rem;
            cursor: pointer;
            transition: color 0.3s;
            z-index: 1000;
        }}
        
        .easter-egg:hover {{
            color: rgba(255, 255, 255, 0.5);
        }}
        
        /* Flicker Effect */
        .flicker {{
            animation: flicker 0.3s infinite;
        }}
        
        @keyframes flicker {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.7; }}
        }}
        
        /* Reset Button */
        .reset-btn {{
            background: transparent;
            color: rgba(255, 255, 255, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 5px 15px;
            border-radius: 15px;
            cursor: pointer;
            margin-top: 20px;
            font-size: 0.8rem;
            transition: all 0.3s;
        }}
        
        .reset-btn:hover {{
            color: rgba(255, 255, 255, 0.8);
            border-color: rgba(255, 255, 255, 0.5);
        }}
    </style>
</head>
<body>
    <div class="noise-overlay"></div>
    <div class="fog-container">
        <div class="fog"></div>
    </div>
    
    <div class="container">
        <div class="scene active" id="scene1">
            <div class="typing-text" id="text1"></div>
            <button class="main-button" onclick="nextScene(1)">Lanjut</button>
        </div>
        
        <div class="scene" id="scene2">
            <div class="typing-text" id="text2"></div>
            <button class="main-button" onclick="nextScene(2)">Aku mau jujur</button>
        </div>
        
        <div class="scene" id="scene3">
            <div class="typing-text" id="text3"></div>
            <button class="main-button" onclick="nextScene(3)">Lanjut</button>
        </div>
        
        <div class="scene" id="scene4">
            <div class="typing-text" id="text4">
                <h1 class="glitch" data-text="Kamu mau nggak jadi pacar aku?">Kamu mau nggak jadi pacar aku?</h1>
            </div>
            
            <div class="choice-container" id="choiceContainer">
                <button class="yes-btn" id="yesBtn" onclick="chooseYes()">YES</button>
                <button class="no-btn" id="noBtn" onclick="avoidNo()">NO</button>
            </div>
            
            <div class="progress-container">
                <div class="progress-bar" id="progressBar"></div>
            </div>
        </div>
        
        <div class="ending-screen" id="endingScreen">
            <div class="typing-text" id="endingText"></div>
            <button class="reset-btn" onclick="resetExperience()">Ulangi Pengalaman</button>
        </div>
    </div>
    
    <div class="easter-egg" onclick="showEasterEgg()">❤️</div>

    <script>
        // Data dari server
        let storyData = {story_data};
        let currentScene = 1;
        let yesClicks = 0;
        let noClicks = 0;
        let startTime = Date.now();
        let randomDialogInterval;
        let yesSize = 1;
        
        // Inisialisasi
        document.addEventListener('DOMContentLoaded', function() {{
            startTime = Date.now();
            loadScene(1);
            showChoiceContainer();
            startRandomDialogs();
        }});
        
        // Load scene dengan typing effect
        function loadScene(sceneNum) {{
            const scene = storyData.SCENES[sceneNum];
            const textElement = document.getElementById(`text${{sceneNum}}`);
            textElement.innerHTML = '';
            
            scene.texts.forEach((text, index) => {{
                setTimeout(() => {{
                    const line = document.createElement('div');
                    line.className = 'typing-line';
                    line.innerHTML = text;
                    textElement.appendChild(line);
                    
                    // Efek glitch acak
                    if (Math.random() > 0.7) {{
                        setTimeout(() => {{
                            line.classList.add('flicker');
                            setTimeout(() => line.classList.remove('flicker'), 300);
                        }}, 500);
                    }}
                }}, index * 1500);
            }});
        }}
        
        // Pindah ke scene berikutnya
        function nextScene(current) {{
            document.getElementById(`scene${{current}}`).classList.remove('active');
            currentScene = current + 1;
            
            if (currentScene <= 4) {{
                document.getElementById(`scene${{currentScene}}`).classList.add('active');
                loadScene(currentScene);
                
                if (currentScene === 4) {{
                    setTimeout(showChoiceContainer, 1000);
                }}
            }}
        }}
        
        // Tampilkan container pilihan
        function showChoiceContainer() {{
            setTimeout(() => {{
                document.getElementById('choiceContainer').classList.add('active');
                positionNoButton();
            }}, 2000);
        }}
        
        // Posisikan tombol NO secara acak
        function positionNoButton() {{
            const noBtn = document.getElementById('noBtn');
            const container = document.querySelector('.choice-container');
            
            const maxX = container.offsetWidth - noBtn.offsetWidth;
            const maxY = container.offsetHeight - noBtn.offsetHeight;
            
            const x = Math.random() * maxX;
            const y = Math.random() * maxY;
            
            noBtn.style.left = `${{x}}px`;
            noBtn.style.top = `${{y}}px`;
        }}
        
        // Hindari tombol NO
        function avoidNo() {{
            noClicks++;
            yesSize += 0.1;
            
            const yesBtn = document.getElementById('yesBtn');
            const noBtn = document.getElementById('noBtn');
            const progressBar = document.getElementById('progressBar');
            
            // Perbesar YES
            yesBtn.style.transform = `scale(${{yesSize}})`;
          
