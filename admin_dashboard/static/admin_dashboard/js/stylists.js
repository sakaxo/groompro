/**
 * File: stylists.js
 *
 * Description:
 *    This script manages the interaction for the Stylist management dashboard in the admin panel.
 *    It includes:
 *      - Dynamic loading and searching of stylists for display.
 *      - Form handling for creating stylists.
 *      - Integration with server-side APIs for CRUD operations.
 *      - UI feedback, including validation messages and loading states.
 *
 * Dependencies:
 *    - jQuery: Used for DOM manipulation and AJAX requests.
 *    - Bootstrap: For UI elements like modals and validation classes.
 *    - Utility Functions: `showNotification`, `deleteRecord`, `configureDeleteModal`.
 *
 * Functions:
 *    - `loadStylistsForDisplay`: Dynamically fetches and displays stylist data with optional search.
 *    - `createBranchStylist`: Handles form submission for adding a stylist with validation.
 *    - `document.ready`: Initializes event listeners and preloads data when the page loads.
 */

/**
 * Dynamically loads and displays stylists in the table.
 *
 * Purpose:
 *    - Fetches stylist data from the server using an AJAX GET request.
 *    - Supports optional search functionality to filter stylists.
 *    - Handles UI states, such as loading spinners and error messages.
 *
 * Args:
 *    - search (string): The search query to filter stylists (default: "").
 *
 * Updates:
 *    - Dynamically populates the `#stylistTableBody` table with stylist data.
 *    - Displays error messages or "No stylist found" messages based on the response.
 */
function loadStylistsForDisplay(search = "") {
  const table = $("#stylistTableBody");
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
    url: "/admin-app/api/stylists/",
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
                        <td> 
                          <a 
                            href="/admin-app/stylists/${stylist.id}/profile/" 
                            class="text-primary"
                            >
                            ${stylist.name}
                          </a>
                        </td>
                        <td>${stylist.email}</td>
                        <td>${stylist.phone}</td>
                        <td>${stylist.branch}</td>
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
 * Handles the form submission for creating a new stylist.
 *
 * Purpose:
 *    - Validates the form using Bootstrap's validation classes.
 *    - Submits the form data to the server using an AJAX POST request.
 *    - Provides feedback, such as loading indicators, success notifications, and validation errors.
 *
 * Updates:
 *    - Hides the modal and resets the form upon successful submission.
 *    - Reloads the stylist list to reflect the new addition.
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
          loadStylistsForDisplay();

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
 * Initializes the page when the DOM is fully loaded.
 *
 * Purpose:
 *    - Preloads stylist data into the table.
 *    - Sets up event listeners for search functionality and form submissions.
 *    - Handles record deletion using a shared `deleteRecord` utility function.
 */
$(document).ready(function () {
  loadStylistsForDisplay(); // Preload stylist data

  // Search functionality
  $("#searchStylist").on("keyup", function () {
    loadStylistsForDisplay($(this).val());
  });

  createBranchStylist(); // Initialize form submission handler

  // Handle delete action
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(loadStylistsForDisplay); // Reload data after deletion
  });
});
