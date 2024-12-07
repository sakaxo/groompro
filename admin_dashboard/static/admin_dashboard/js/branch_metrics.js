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
        $("#totalManagersCounter")
          .text(data.totalManagers || 0)
          .attr("data-target", data.totalManagers || 0);
        $("#totalCustomersCounter")
          .text(data.totalCustomers || 0)
          .attr("data-target", data.totalCustomers || 0);
        $("#totalAppointmentsCounter")
          .text(data.totalAppointments || 0)
          .attr("data-target", data.totalAppointments || 0);
      },
      error: function (error) {
        console.error("Error fetching counter data:", error);

        // Set counters to 0 in case of an error
        $("#totalServicesCounter").text(0).attr("data-target", 0);
        $("#totalManagersCounter").text(0).attr("data-target", 0);
        $("#totalCustomersCounter").text(0).attr("data-target", 0);
        $("#totalAppointmentsCounter").text(0).attr("data-target", 0);
      },
    });
  }

  // Fetch counters on page load
  fetchAndUpdateCounters();

  // Poll the server every 30 seconds
  setInterval(fetchAndUpdateCounters, 30000);
});
