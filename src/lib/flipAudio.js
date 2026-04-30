import { cardFlipAudioAsset } from "../assets/paths";

let audioContext;
let audioBuffer;
let loadingPromise;

function getAudioContext() {
  if (typeof window === "undefined") {
    return null;
  }

  const Context = window.AudioContext || window.webkitAudioContext;

  if (!Context) {
    return null;
  }

  if (!audioContext) {
    audioContext = new Context();
  }

  return audioContext;
}

async function loadFlipAudio() {
  const context = getAudioContext();

  if (!context) {
    return null;
  }

  if (!loadingPromise) {
    loadingPromise = fetch(cardFlipAudioAsset)
      .then((response) => response.arrayBuffer())
      .then((buffer) => context.decodeAudioData(buffer))
      .then((decoded) => {
        audioBuffer = decoded;
        return decoded;
      })
      .catch(() => null);
  }

  return loadingPromise;
}

export async function primeFlipAudio() {
  const context = getAudioContext();

  if (!context) {
    return;
  }

  if (context.state === "suspended") {
    try {
      await context.resume();
    } catch {
      return;
    }
  }

  await loadFlipAudio();
}

export async function playFlipAudio() {
  await primeFlipAudio();

  if (!audioContext || !audioBuffer) {
    return;
  }

  const source = audioContext.createBufferSource();
  source.buffer = audioBuffer;
  source.connect(audioContext.destination);
  source.start(0);
}
