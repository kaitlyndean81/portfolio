import botanicalSprig from '../assets/botanical-sprig.svg'
import birdSprig from '../assets/bird-sprig.svg'
function Home() {
  return (
    <section className="home-page">
      <img
  src={botanicalSprig}
  alt=""
  className="home-botanical"
  aria-hidden="true"
/>
<img src={birdSprig} alt="" className="home-bird" aria-hidden="true" />
      <div className="home-intro">
        <p className="eyebrow">I'm so happy you're here!</p>

        <h1>
          A green leaf for 
          <span> everything I see.</span>
        </h1>

        <p className="home-introduction">
         I'm always finding something new to learn, something interesting to explore, or another question I want to understand.
         My interests take me through technology, nature, animals, science, and everything in between.
        </p>

        <p className="home-description">
          This is my little corner of the internet where I collect ideas, document things I'm learning, share occasional thoughts, and explore the subjects that catch my curiosity.
          There's always something new to discover, and this is where I get to keep track of it all.
        </p>
      </div>

      <div className="home-decoration">
        <p>Explore · Discover · Create </p>
      </div>
      <img
  src={botanicalSprig}
  alt=""
  className="home-botanical-secondary"
  aria-hidden="true"
/>
    </section>
  )
}

export default Home
