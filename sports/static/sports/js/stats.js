async function fetchStats() {
  try {
    const response = await fetch("/api/stats/");
    const data = await response.json();

    const container = document.getElementById("leaderboards");
    container.innerHTML = "";

    for (const sport in data) {
      const teams = Object.entries(data[sport]).sort(
        (a, b) => b[1].points - a[1].points
      );

      let html = `<div class="sport-header ${sport}">${sport} Leaderboard</div>`;

      html += `<div class="table-wrapper"><table>`;

      html += `<thead>
        <tr>
          <th>Team</th>
          <th>Matches</th>
          <th>Wins</th>
          <th>Draws</th>
          <th>Losses</th>
          <th>Points</th>
          <th>Win/Loss Ratio</th>
        </tr>
      </thead>`;

      html += `<tbody>`;
      for (const [team, stats] of teams) {
        html += `<tr>
          <td>${team}</td>
          <td>${stats.matches}</td>
          <td>${stats.wins}</td>
          <td>${stats.draws}</td>
          <td>${stats.losses}</td>
          <td>${stats.points}</td>
          <td>${stats.win_loss_ratio.toFixed(2)}</td>
        </tr>`;
      }
      html += `</tbody>`;

      html += `</table></div>`;
      container.innerHTML += html;
    }
  } catch (err) {
    console.error("Error fetching stats:", err);
  }
}

document.addEventListener("DOMContentLoaded", fetchStats);
