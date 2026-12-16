let puntos = 0, correctas = 0, incorrectas = 0, actual = 0;

function irQuiz(){ document.getElementById('quiz').scrollIntoView({behavior:'smooth'}); }
function irComposta(){ document.getElementById('composta').scrollIntoView({behavior:'smooth'}); }

function cargarPregunta(){
  if(actual >= PREGUNTAS.length){
    document.getElementById('pregunta').innerText = "¡Terminaste el examen! 🎉";
    document.getElementById('opciones').innerHTML = "<p>Ya contestaste todas. Guarda tus puntos.</p>";
    return;
  }
  let p = PREGUNTAS[actual];
  document.getElementById('pregunta').innerText = p.q;
  document.getElementById('numPregunta').innerText = (actual+1) + " / " + PREGUNTAS.length;
  let html = "";
  p.opts.forEach(o => {
    html += `<button onclick="responder(this, '${o.replace(/'/g,"")}')">${o}</button>`;
  });
  document.getElementById('opciones').innerHTML = html;
}

function responder(btn, resp){
  let correcta = PREGUNTAS[actual].a;
  if(resp === correcta){
    puntos += 10; correctas++;
    btn.classList.add('correct');
    alert("¡Correcto! +10 puntos");
  } else {
    incorrectas++;
    btn.classList.add('wrong');
    alert("Incorrecto. La correcta era: " + correcta);
  }
  document.getElementById('puntos').innerText = puntos;
  document.getElementById('puntosHero').innerText = puntos;
  document.getElementById('correctas').innerText = correctas;
  document.getElementById('incorrectas').innerText = incorrectas;
  document.getElementById('barra').style.width = (actual / PREGUNTAS.length * 100) + "%";
  document.getElementById('nivel').innerText = puntos >= 200 ? "Avanzado" : puntos >= 100 ? "Intermedio" : "Principiante";
  actual++;
  setTimeout(cargarPregunta, 600);
}

async function guardarPuntos(){
  await fetch('/api/puntos', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({nombre:'Alejandro Rodríguez Atempa', puntos})});
  alert("Puntos guardados ✅");
  cargarRanking();
}

async function cargarRanking(){
  try{
    let r = await fetch('/api/ranking'); let d = await r.json();
    let html = "<h3>🏆 Ranking</h3>";
    d.forEach(x => html += `<p>${x.nombre} - ${x.puntos} pts</p>`);
    document.getElementById('ranking').innerHTML = html;
  }catch(e){}
}

cargarPregunta();
cargarRanking();