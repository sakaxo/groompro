/**
 * File: branch_metrics.js
 *
 * Description:
 *    This script handles the fetching and dynamic updating of branch metrics on the admin dashboard.
 *    It includes:
 *      - Fetching metrics for total services, stylists, managers, and appointments.
 *      - Dynamically updating the counter values on the page.
 *      - Polling the server periodically to refresh metrics.
 *
 * Dependencies:
 *    - jQuery: For AJAX requests and DOM manipulation.
 *
 * Features:
 *    - Updates metric counters with real-time data fetched from the server.
 *    - Provides fallback values (0) in case of errors.
 *    - Periodically polls the server to keep metrics up to date.
 */

/**
 * Fetches branch metrics from the server and updates the counter elements on the page.
 *
 * Purpose:
 *    - Sends an AJAX GET request to fetch real-time branch metrics.
 *    - Dynamically updates counter elements on the page with the retrieved data.
 *    - Provides fallback values (0) in case of server errors.
 *
 * Updates:
 *    - The text content and `data-target` attribute of the following elements:
 *      - `#totalServicesCounter`
 *      - `#totalStylistsCounter`
 *      - `#totalManagersCounter`
 *      - `#totalAppointmentsCounter`
 *
 * Args:
 *    - None
 *
 * Returns:
 *    - None
 */
$(document).ready(function () {
  const url = $("#branchContainer").data("branch-metrics-url");

  // Function to fetch and update counter values
  function fetchAndUpdateCounters() {
    $.ajax({
      url: url,
      method: "GET",
      success: function (data) {
        // Update counters dynamically with data from the server
        $("#totalServicesCounter")
          .text(data.totalServices || 0)
          .attr("data-target", data.totalServices || 0);

        $("#totalStylistsCounter")
          .text(data.totalStylists || 0)
          .attr("data-target", data.totalStylists || 0);

        $("#totalManagersCounter")
          .text(data.totalManagers || 0)
          .attr("data-target", data.totalManagers || 0);

        $("#totalAppointmentsCounter")
          .text(data.totalAppointments || 0)
          .attr("data-target", data.totalAppointments || 0);
      },
      error: function (error) {
        console.error("Error fetching counter data:", error);

        // Set counters to 0 in case of an error
        $("#totalServicesCounter").text(0).attr("data-target", 0);
        $("#totalStylistsCounter").text(0).attr("data-target", 0);

        $("#totalManagersCounter").text(0).attr("data-target", 0);
        $("#totalAppointmentsCounter").text(0).attr("data-target", 0);
      },
    });
  }

  // Fetch counters on page load
  fetchAndUpdateCounters();

  // Poll the server every 30 seconds
  setInterval(fetchAndUpdateCounters, 30000);
});
