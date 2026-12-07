import { asset } from '../../lib/paths';
import PageLink from '../PageLink';

export default function TeamsContent() {
  return (
    <>
      <h1>Our Teams</h1>
      <p>
        Our flagship, academy, Masters, and Game Changers rosters across Overwatch and VALORANT.
      </p>

      <section>
        <h3>Overwatch</h3>
        <div className="team-grid">
          <PageLink className="team-card" href="teams/overwatch-team1.html">
            <img src={asset('assets/uploads/zodiac-logo.png')} alt="Zodiac team logo" />
            <h4>Zodiac</h4>
            <p>Flagship team</p>
          </PageLink>
          <PageLink className="team-card" href="teams/overwatch-stallions.html">
            <img
              src={asset('assets/uploads/stallions-logo.png')}
              alt="Zodiac Stallions team logo"
            />
            <h4>Stallions</h4>
            <p>Masters team</p>
          </PageLink>
          <PageLink className="team-card" href="teams/overwatch-team5.html">
            <img src={asset('assets/uploads/monkey-logo.png')} alt="Monkeys team logo" />
            <h4>Monkeys</h4>
            <p>Academy team</p>
          </PageLink>
          <PageLink className="team-card" href="teams/overwatch-team2.html">
            <img src={asset('assets/uploads/piggies-logo.png')} alt="Piggies team logo" />
            <h4>Piggies</h4>
            <p>Academy team</p>
          </PageLink>
        </div>
      </section>

      <section>
        <h3>VALORANT</h3>
        <div className="team-grid">
          <PageLink className="team-card" href="teams/valorant-team1.html">
            <img src={asset('assets/uploads/zodiac-logo.png')} alt="Zodiac team logo" />
            <h4>Zodiac</h4>
            <p>Flagship team</p>
          </PageLink>
          <PageLink className="team-card" href="teams/valorant-team3.html">
            <img src={asset('assets/uploads/dragons-logo.svg')} alt="Dragons team logo" />
            <h4>Dragons</h4>
            <p>Game Changers team</p>
          </PageLink>
          <PageLink className="team-card" href="teams/valorant-snakes.html">
            <img src={asset('assets/uploads/snakes-logo.png')} alt="Zodiac Snakes team logo" />
            <h4>Snakes</h4>
            <p>Academy team</p>
          </PageLink>
        </div>
      </section>
    </>
  );
}
