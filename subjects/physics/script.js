/**
 * EduVision Physics Subject Page Script
 */

import { showModal } from '../../shared/components/modal.js';
import { createEl } from '../../shared/libs/utils.js';

const API_BASE = 'http://localhost:5000/api/tta';

// Initialize page
document.addEventListener('DOMContentLoaded', () => {
  console.log('🚀 Physics Page Loaded');
  
  // Scene Breakdown Collapse
  const collapseBtn = document.querySelector('.collapse-btn');
  const breakdownContent = document.getElementById('breakdown-content');
  
  if (collapseBtn && breakdownContent) {
    collapseBtn.addEventListener('click', () => {
      const isExpanded = collapseBtn.getAttribute('aria-expanded') === 'true';
      breakdownContent.classList.toggle('collapsed', isExpanded);
      collapseBtn.setAttribute('aria-expanded', !isExpanded);
      collapseBtn.textContent = isExpanded ? '+' : '−';
    });
  }

  // Generate Button Setup
  const generateBtn = document.getElementById('generate-btn');
  const topicInput = document.getElementById('topic-input');
  
  if (generateBtn && topicInput) {
    generateBtn.addEventListener('click', async (e) => {
      e.preventDefault();
      const topic = topicInput.value.trim();
      
      if (!topic) {
        alert('Please enter a physics topic');
        return;
      }
      
      try {
        await generateContent(topic);
      } catch (error) {
        console.error('Generation failed:', error);
      }
    });

    topicInput.addEventListener('keypress', (e) => {
      if (e.key === 'Enter') generateBtn.click();
    });
  }
});

/**
 * Generate content for the three boxes (Audio, Summary, MCQ)
 */
async function generateContent(topic) {
  const generateBtn = document.getElementById('generate-btn');
  const originalText = generateBtn ? generateBtn.textContent : 'Generate';
  
  try {
    if (generateBtn) {
      generateBtn.disabled = true;
      generateBtn.textContent = 'Generating...';
    }
    
    clearBoxes();
    
    const response = await fetch(`${API_BASE}/process`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        topic: topic,
        subject: 'physics'
      })
    });
    
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    
    const data = await response.json();
    
    populateSummaryBox(data.summary || 'No summary available');
    populateMCQBox(data.questions || 'No questions available');
    
    // Prioritize URL for more reliable loading
    const audioUrl = data.audio_url || data.audio;
    populateAudioBox(topic, null, audioUrl, data.audio_filename);
    
    if (data.video_path) {
      pollAndDisplayVideo(data.video_path, topic);
    }
    
  } catch (error) {
    console.error('Error:', error);
    alert(`Failed to generate content: ${error.message}`);
  } finally {
    if (generateBtn) {
      generateBtn.disabled = false;
      generateBtn.textContent = originalText;
    }
  }
}

function populateAudioBox(topic, audioData, audioUrl, audioFilename) {
  const audioBoxContent = document.getElementById('audio-box-content');
  if (!audioBoxContent) return;
  
  audioBoxContent.innerHTML = `
    <div id="audio-status" style="margin-bottom: 8px; padding: 8px; background: rgba(0, 255, 100, 0.1); border-radius: 4px; font-size: 14px; color: var(--physics);">
      🎵 Preparing narration...
    </div>
    <div class="audio-player-container" style="display: none; width: 100%; margin-bottom: 8px;">
      <audio id="physics-audio-player" controls style="width: 100%; height: 40px;">
        Your browser does not support the audio element.
      </audio>
    </div>
  `;
  
  const audioStatus = document.getElementById('audio-status');
  const audioPlayer = document.getElementById('physics-audio-player');
  const audioContainer = audioBoxContent.querySelector('.audio-player-container');
  
  const setAudio = (src) => {
    audioPlayer.src = src;
    audioContainer.style.display = 'block';
    audioStatus.textContent = '✅ Audio Ready (Syncing with Video)';
    audioStatus.style.color = '#00ff00';
  };

  if (audioData) {
    setAudio(audioData);
  } else if (audioUrl) {
    const fullUrl = audioUrl.startsWith('http') || audioUrl.startsWith('data:') 
      ? audioUrl 
      : `http://localhost:5000${audioUrl}`;
    setAudio(fullUrl);
  }
}

function populateSummaryBox(summary) {
  const summaryBoxContent = document.getElementById('summary-box-content');
  if (!summaryBoxContent) return;
  
  const escapedSummary = summary.replace(/\n/g, '<br>');
  summaryBoxContent.innerHTML = `<div style="padding: 12px; color: #FFF; line-height: 1.6;">${escapedSummary}</div>`;
}

function populateMCQBox(questionsText) {
  const mcqBoxContent = document.getElementById('mcq-box-content');
  if (!mcqBoxContent) return;
  
  mcqBoxContent.innerHTML = '';
  if (!questionsText || questionsText.startsWith('Error')) {
    mcqBoxContent.innerHTML = '<p>No questions available.</p>';
    return;
  }

  const questionBlocks = questionsText.split(/\n(?=\d+\))/);
  
  questionBlocks.forEach((block, index) => {
    if (!block.trim()) return;
    const lines = block.trim().split('\n').filter(l => l.trim());
    if (lines.length < 6) return;
    
    const questionMatch = lines[0].match(/^\d+\)\s*(.+)/);
    if (!questionMatch) return;
    const questionText = questionMatch[1];
    
    const options = [];
    for (let i = 1; i < 5; i++) {
        const optionMatch = lines[i]?.match(/^([A-D])\)\s*(.+)/);
        if (optionMatch) options.push({ letter: optionMatch[1], text: optionMatch[2] });
    }
    
    const answerMatch = lines.find(l => l.includes('Answer:'))?.match(/Answer:\s*([A-D])/i);
    const correctAnswer = answerMatch ? answerMatch[1].toUpperCase() : null;
    if (!correctAnswer || options.length < 4) return;
    
    const card = document.createElement('div');
    card.className = 'mcq-question-card';
    card.style.cssText = 'padding: 1rem; background: rgba(255,255,255,0.05); border-radius: 8px; margin-bottom: 1rem; border: 1px solid rgba(255,255,255,0.1);';
    card.innerHTML = `
      <div style="font-weight: 600; margin-bottom: 1rem;">${index + 1}. ${questionText}</div>
      <div style="display: grid; gap: 0.5rem;">
        ${options.map(opt => `<button class="main-option-btn" data-letter="${opt.letter}" data-correct="${opt.letter === correctAnswer}" style="text-align: left; padding: 0.75rem; background: rgba(255,255,255,0.05); border: 1px solid rgba(255,255,255,0.1); border-radius: 4px; border: 1px solid rgba(255,255,255,0.1); color: #fff; cursor: pointer;">${opt.letter}) ${opt.text}</button>`).join('')}
      </div>
      <div class="feedback-${index}" style="margin-top: 1rem; font-weight: 600; display: none;"></div>
    `;
    mcqBoxContent.appendChild(card);
    
    const btns = card.querySelectorAll('.main-option-btn');
    btns.forEach(btn => {
      btn.addEventListener('click', () => {
        const isCorrect = btn.dataset.correct === 'true';
        const feedback = card.querySelector(`.feedback-${index}`);
        btns.forEach(b => b.disabled = true);
        if (isCorrect) {
          btn.style.background = 'rgba(0, 255, 0, 0.2)';
          btn.style.borderColor = '#00ff00';
          feedback.textContent = '✅ Correct!';
          feedback.style.color = '#00ff00';
        } else {
          btn.style.background = 'rgba(255, 0, 0, 0.2)';
          btn.style.borderColor = '#ff0000';
          btns.forEach(b => { if (b.dataset.correct === 'true') { b.style.background = 'rgba(0, 255, 0, 0.2)'; b.style.borderColor = '#00ff00'; } });
          feedback.textContent = `❌ Incorrect. The correct answer is ${correctAnswer}.`;
          feedback.style.color = '#ff0000';
        }
        feedback.style.display = 'block';
      });
    });
  });
}

function pollAndDisplayVideo(videoPath, topic) {
  const previewCanvas = document.getElementById('preview-canvas');
  if (!previewCanvas) return;
  
  previewCanvas.innerHTML = `<div style="text-align: center; color: var(--physics); padding: 40px;">🎬 Rendering animation...</div>`;
  
  const videoUrl = `http://localhost:5000${videoPath}`;
  const interval = setInterval(async () => {
    try {
      const res = await fetch(videoUrl, { method: 'HEAD' });
      if (res.ok) {
        clearInterval(interval);
        displaySyncedVideo(videoUrl);
      }
    } catch (e) {}
  }, 2000);
}

function displaySyncedVideo(videoUrl) {
  const previewCanvas = document.getElementById('preview-canvas');
  const audioPlayer = document.getElementById('physics-audio-player');
  
  if (!previewCanvas) return;
  
  previewCanvas.innerHTML = `
    <video id="physics-video-player" src="${videoUrl}" controls style="width: 100%; height: 100%; background: #000; border-radius: 8px;"></video>
  `;
  
  const videoPlayer = document.getElementById('physics-video-player');
  
  if (videoPlayer && audioPlayer) {
    // Synchronized playback logic
    videoPlayer.addEventListener('play', () => audioPlayer.play());
    videoPlayer.addEventListener('pause', () => audioPlayer.pause());
    videoPlayer.addEventListener('seeking', () => {
      audioPlayer.currentTime = videoPlayer.currentTime;
    });
    
    // Auto-play both when ready
    videoPlayer.play().catch(() => {
      console.log('Autoplay blocked by browser');
    });
  }
}

function clearBoxes() {
  ['audio-box-content', 'summary-box-content', 'mcq-box-content'].forEach(id => {
    const el = document.getElementById(id);
    if (el) el.innerHTML = '<p class="box-placeholder">Processing...</p>';
  });
  
  const previewCanvas = document.getElementById('preview-canvas');
  if (previewCanvas) {
    previewCanvas.innerHTML = `<div class="canvas-placeholder"><p>Animation canvas will appear here</p></div>`;
  }
}
