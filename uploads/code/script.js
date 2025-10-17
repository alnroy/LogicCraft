// script.js — works with your existing HTML/CSS
document.addEventListener('DOMContentLoaded', () => {
  const CERT_FOLDER = 'certificate'; // folder where PDFs are stored

  // Map course keys to file names
  const fileMap = {
    math101: 'math101.pdf',
    physics: 'physics.pdf',
    programming: 'programming.pdf',
    chemistry: 'chemistry.pdf'
  };

  // Load enrolled courses from localStorage
  let enrolled = JSON.parse(localStorage.getItem('enrolledCourses')) || [];

  // Go through each card in your HTML
  document.querySelectorAll('.card').forEach(card => {
    const courseKey = card.dataset.course; // from data-course="math101"
    const btn = card.querySelector('.enroll-btn');

    // If already enrolled, make button a download link
    if (enrolled.includes(courseKey)) {
      setDownloadButton(btn, courseKey);
    } else {
      // Otherwise, set enroll action
      btn.addEventListener('click', () => {
        enrolled.push(courseKey);
        localStorage.setItem('enrolledCourses', JSON.stringify(enrolled));
        setDownloadButton(btn, courseKey);
      });
    }
  });

  // Helper: turn the button into a download link
  function setDownloadButton(button, courseKey) {
    button.textContent = 'Download Certificate';
    button.onclick = () => {
      window.location.href = `${CERT_FOLDER}/${fileMap[courseKey]}`;
    };
  }
});
