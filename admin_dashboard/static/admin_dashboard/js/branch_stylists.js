/**
 * File: branch_stylists.js
 *
 * Description:
 *    This script manages the interaction for the branch-specific stylist management dashboard.
 *    It includes:
 *      - Fetching and dynamically displaying branch-specific stylists in a table.
 *      - Creating new stylists and associating them with a branch.
 *      - Searching branch stylists by name, email, or phone.
 *      - Deleting branch stylists with confirmation.
 *
 * Dependencies:
 *    - jQuery: For DOM manipulation and AJAX requests.
 *    - Bootstrap: For modals and form validation.
 *    - Utility Functions: `showNotification`, `deleteRecord`, `configureDeleteModal`.
 *
 * Functions:
 *    - `loadBranchStylists`: Dynamically fetches and displays branch-specific stylist data.
 *    - `createBranchStylist`: Handles form submission for adding a new branch stylist.
 *    - `document.ready`: Initializes event listeners and preloads stylist data on page load.
 */

/**
 * Fetches and displays stylists associated with the current branch.
 *
 * Purpose:
 *    - Sends an AJAX GET request to retrieve branch-specific stylists.
 *    - Dynamically populates the `#stylistsTableBody` table.
 *    - Provides appropriate UI feedback for loading, no results, or errors.
 *
 * Args:
 *    - search (string): Optional search query to filter stylists (default: "").
 *
 * Updates:
 *    - Populates the table with branch stylist data or displays appropriate messages.
 */
function loadBranchStylists(search = "") {
  const table = $("#stylistsTableBody");

  table.empty().html(`
          <tr>
              <td colspan="7" class="text-center">
                  <div class="spinner-border text-primary" role="status">
                      <span class="sr-only">Loading...</span>
                  </div>
              </td>
          </tr>
      `);

  const url = $("#branchContainer").data("branch-stylists-url");

  $.ajax({
    url: url,
    type: "GET",
    data: {
      search: search,
    },
    success: function (response) {
      table.empty();
      if (response.stylists.length > 0) {
        response.stylists.forEach((stylist, index) => {
          let statusBadge;
          switch (stylist.status) {
            case "active":
              statusBadge = `<span class="badge text-bg-success">Active</span>`;
              break;
            case "on_leave":
              statusBadge = `<span class="badge text-bg-warning">On Leave</span>`;
              break;
            case "retired":
              statusBadge = `<span class="badge text-bg-danger">Retired</span>`;
              break;
            default:
              statusBadge = `<span class="badge text-bg-secondary">Unknown</span>`;
              break;
          }
          table.append(`
                      <tr>
                          <td>${index + 1}</td>
                          <td >
                             <a 
                                href="/admin-app/stylists/${
                                  stylist.id
                                }/profile/" 
                                class="text-primary"
                                title="View Profile"
                            >
                                ${stylist.name}
                            </a>
                          </td>
                          <td>${stylist.email}</td>
                          <td>${stylist.phone}</td>
                          <td>${stylist.experience_level}</td>
                          <td>${statusBadge}</td>
                          <td>
                              <a 
                                  href="/admin-app/stylists/${
                                    stylist.id
                                  }/profile/" 
                                  class="btn btn-sm btn-primary"
                              >
                                  Profile
                              </a>
  
                              <button 
                                  class="btn btn-sm btn-danger"  
                                  onclick="configureDeleteModal('Stylist', '${
                                    stylist.id
                                  }', '/admin-app/api/stylist/delete/')">
                                  Delete
                                </button>
                          </td>
                          `);
        });
      } else {
        table.html(`
                      <tr>
                          <td colspan="7" class="text-center">
                              <div class="text-muted p-3" >
                                  No stylist found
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
 * Handles form submission for creating a new branch stylist.
 *
 * Purpose:
 *    - Validates the form using Bootstrap's validation classes.
 *    - Submits form data via an AJAX POST request to create a new stylist.
 *    - Provides UI feedback, such as loading indicators, success messages, or validation errors.
 *
 * Updates:
 *    - On success: Closes the modal, resets the form, reloads the stylist list, and shows a notification.
 *    - On failure: Displays server-side validation errors.
 */
function createBranchStylist() {
  const form = $("#addStylistForm");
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
          $("#createBranchStylistModal").modal("hide");
          form.trigger("reset");
          form.removeClass("was-validated");

          // Reload stylist list
          loadBranchStylists();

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

/**
 * Initializes the branch-specific stylist management page.
 *
 * Purpose:
 *    - Preloads branch stylists into the table on page load.
 *    - Sets up event listeners for searching, creating, and deleting stylists.
 *
 * Features:
 *    - Dynamic search for branch stylists.
 *    - Handles form submission for creating new stylists.
 *    - Deletes a stylist and reloads the stylist list upon success.
 */
$(document).ready(function () {
  loadBranchStylists(); // Preload branch stylists

  // Search functionality
  $("#searchBranchStylists").on("keyup", function () {
    loadBranchStylists($(this).val());
  });

  createBranchStylist(); // Initialize form submission handler

  // Handle delete action
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(loadBranchStylists); // Reload data after deletion
  });
});
