/**
 * Dynamically loads and displays branch managers in the table.
 *
 * Purpose:
 *    - Fetches branch manager data from the server using an AJAX GET request.
 *    - Supports optional search functionality to filter managers.
 *    - Handles UI states, such as loading spinners and error messages.
 *
 * Args:
 *    - search (string): The search query to filter managers (default: "").
 *
 * Updates:
 *    - Dynamically populates the `#managerTableBody` table with manager data.
 *    - Displays error messages or "No manager found" messages based on the response.
 */
function loadManagersForDisplay(search = "") {
  const table = $("#managerTableBody");
  table.empty().html(`
          <tr>
              <td colspan="7" class="text-center">
                  <div class="spinner-border text-primary" role="status">
                      <span class="sr-only">Loading...</span>
                  </div>
              </td>
          </tr>
      `);

  $.ajax({
    url: "/admin-app/api/managers/",
    type: "GET",
    data: {
      search: search,
    },
    success: function (response) {
      table.empty();

      if (response.managers.length > 0) {
        response.managers.forEach((manager, index) => {
          table.append(`
                      <tr>
                          <td>${index + 1}</td>
                          <td> 
                            <a 
                              href="/admin-app/managers/${manager.id}/profile/" 
                              class="text-primary"
                              >
                              ${manager.name}
                            </a>
                          </td>
                          <td>${manager.email}</td>
                          <td>${manager.phone}</td>
                          <td>${manager.branch_count} Branch</td>
                          <td>
                              <a 
                                  href="/admin-app/managers/${
                                    manager.id
                                  }/profile/" 
                                  class="btn btn-sm btn-primary"
                              >
                                  Profile
                              </a>
  
                              <button 
                                  class="btn btn-sm btn-danger"  
                                  onclick="configureDeleteModal('Manager', '${
                                    manager.id
                                  }', '/admin-app/api/manager/delete/')">
                                  Delete
                                </button>
                          </td>
                      </tr>
                  `);
        });
      } else {
        table.html(`
                      <tr>
                          <td colspan="7" class="text-center">
                              <div class="text-muted p-3" >
                                  No manager found
                              </div>
                          </td>
                      </tr>
                  `);
      }
    },
    error: function (error) {
      console.error(error);
      table.html(`
          <tr>
              <td colspan="7" class="text-center">
                  <div class="text-danger" >
                      ${error.statusText}
                  </div>
              </td>
          </tr>
            `);
    },
  });
}

/**
 * Handles the form submission for creating a new branch manager.
 *
 * Purpose:
 *    - Validates the form using Bootstrap's validation classes.
 *    - Submits the form data to the server using an AJAX POST request.
 *    - Provides feedback, such as loading indicators, success notifications, and validation errors.
 *
 * Updates:
 *    - Hides the modal and resets the form upon successful submission.
 *    - Reloads the manager list to reflect the new addition.
 */
function createBranchManager() {
  const form = $("#addBranchManagerForm"); // Update to match the manager form ID
  let btn = form.find("button[type='submit']");

  form.on("submit", function (e) {
    e.preventDefault();
    btn.prop("disabled", true).html(`
            <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span>
            Loading...
            `);

    // Trigger Bootstrap validation
    if (!this.checkValidity()) {
      e.stopPropagation();
      form.addClass("was-validated");
      btn.prop("disabled", false).html("Save");
      return;
    }

    const url = form.attr("action");
    const data = form.serialize();

    // Reset validation messages
    form.find(".invalid-feedback").text("");

    $.ajax({
      url: url,
      type: "POST",
      data: data,
      success: function (response) {
        btn.prop("disabled", false).html("Save");

        if (response.success) {
          // Hide modal and reset form
          $("#createBranchManagerModal").modal("hide"); // Update to the manager modal ID
          form.trigger("reset");
          form.removeClass("was-validated");

          // Reload manager list
          loadManagersForDisplay(); // Update to the manager list loader function

          // Show notification
          showNotification(response.message, response.success);
        } else {
          // Handle server-side validation errors
          if (response.errors) {
            for (const [key, value] of Object.entries(response.errors)) {
              const inputField = $(`[name="${key}"]`);
              inputField.addClass("is-invalid");
              inputField.next(".invalid-feedback").text(value);
            }
          }
        }
      },
      error: function (error) {
        btn.prop("disabled", false).html("Save");
        console.error(error);
        showNotification(error.statusText, false);
      },
    });
  });
}

// document ready function
$(document).ready(function () {
  // Load managers on page load
  loadManagersForDisplay();

  // Search managers
  $("#searchManager").on("input", function () {
    const search = $(this).val().trim();
    loadManagersForDisplay(search);
  });

  // Create manager
  createBranchManager();

  // Handle delete action
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(loadManagersForDisplay); // Reload data after deletion
  });
});
