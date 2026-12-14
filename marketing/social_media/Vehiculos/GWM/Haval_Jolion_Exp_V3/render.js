async function exportAllPosters() {
  const posters = document.querySelectorAll('.poster');
  for (let i = 0; i < posters.length; i++) {
    const canvas = await html2canvas(posters[i], { width: 1080, height: 1350, scale: 1, useCORS: true });
    const link = document.createElement('a');
    link.download = `Haval_Jolion_V3_Slide_0${i + 1}.png`;
    link.href = canvas.toDataURL('image/png');
    link.click();
  }
}
