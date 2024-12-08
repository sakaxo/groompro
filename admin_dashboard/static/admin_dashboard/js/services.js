/**
 * File: services.js
 *
 * Description:
 *    This script manages the interaction for the Service management dashboard in the admin panel.
 *    It includes:
 *      - Fetching and dynamically displaying services in a table.
 *      - Creating and updating service details via a modal form.
 *      - Deleting services with confirmation.
 *      - Searching services based on user input.
 *
 * Dependencies:
 *    - jQuery: For DOM manipulation and AJAX requests.
 *    - Bootstrap: For modals and form validation classes.
 *    - Utility Functions: `showNotification`, `deleteRecord`, `configureDeleteModal`.
 *
 * Functions:
 *    - `fetchServices`: Fetches service data and populates the services table.
 *    - `createUpdateService`: Handles service creation and updates with form validation.
 *    - `openServiceModal`: Opens the service modal for adding or editing services.
 *    - `document.ready`: Initializes event listeners and preloads data when the page loads.
 */

/**
 * Fetches services from the server and updates the services table.
 *
 * Purpose:
 *    - Fetches service data via an AJAX GET request.
 *    - Dynamically populates the `#servicesTableBody` table.
 *    - Displays appropriate messages for loading, errors, or no results.
 *
 * Args:
 *    - search (string): Optional search query to filter services (default: "").
 *
 * Updates:
 *    - Populates the service table with fetched data or appropriate messages.
 */
function fetchServices(search = "") {
  var table = $("#servicesTableBody");
  table.empty();
  table.append(
    `<tr>
          <td colspan="5" class="text-center py-3">
              <div class="spinner-border text-primary " role="status">
                  <span class="sr-only">Loading...</span>
              </div>
          </td>
      </tr>
      `
  );

  $.ajax({
    url: "/admin-app/api/services/",
    type: "GET",
    data: {
      search: search,
    },

    success: function (response) {
      var data = response.services;

      table.empty();
      if (data.length == 0) {
        table.append(
          `<tr><td colspan="7" class="text-center">No Services Found</td></tr>`
        );
      } else {
        $.each(data, function (index, service) {
          let serviceInfo = {
            id: service.id,
            name: service.name,
            description: service.description,
            duration: service.duration,
            base_price: service.base_price,
          };
          table.append(
            `<tr>
                <td>${index + 1}</td>
                <td>${service.name}</td>
                <td>${service.duration} minutes</td>
                <td>$ ${service.base_price}</td>
                <td>${service.created_at}</td>
                <td>${service.updated_at}</td>
                <td>
                  <button 
                    class="btn btn-sm btn-primary" 
                    onclick="openServiceModal({
                        id: '${service.id}',
                        name: '${service.name}',
                        description: '${service.description}',
                        duration: '${service.duration}',
                        base_price: '${service.base_price}',
                    })" >
                        Edit
                    </button>
                  <button class="btn btn-sm btn-danger"  onclick="configureDeleteModal('Service', '${
                    service.id
                  }', '/admin-app/api/service/delete/')">Delete</button>
                </td>
              </tr>`
          );
        });
      }
    },
  });
}

/**
 * Handles service creation or updates via form submission.
 *
 * Purpose:
 *    - Validates the form and submits data via AJAX to create or update a service.
 *    - Provides UI feedback for processing, success, or errors.
 *
 * Updates:
 *    - On success: Closes the modal, reloads the service list, and shows a notification.
 *    - On failure: Displays server-side validation errors.
 */
function createUpdateService() {
  const form = $("#serviceForm");

  form.on("submit", function (event) {
    event.preventDefault();

    if (!this.checkValidity()) {
      form.addClass("was-validated");
      return;
    }

    //form valid, remove was-validated class
    form.removeClass("was-validated");

    const formData = form.serialize();
    const url = form.attr("action");
    const btn = $("#serviceModalSubmit");
    const id = $("#service-id").val();

    // Disable button and show processing state
    btn.prop("disabled", true).html(`
      <span class="spinner-border spinner-border-sm" role="status" aria-hidden="true"></span> Processing...
    `);

    // Perform AJAX request
    $.ajax({
      url: url,
      type: "POST",
      data: formData,
      success: function (response) {
        btn.prop("disabled", false).text(id === "" ? "Save" : "Update");

        if (response.success) {
          showNotification(response.message, response.success);
          fetchServices(); // Refresh the list of services
          $("#serviceModal").modal("hide");
        } else {
          // Display error messages
          const errors = response.errors;
          for (const field in errors) {
            const input = $(`[name="${field}"]`);
            input.addClass("is-invalid");
            input.siblings(".invalid-feedback").text(errors[field]);
          }
        }
      },
      error: function (error) {
        btn.prop("disabled", false).text(id === "" ? "Save" : "Update");
        const err = error.responseJSON.message || "An error occurred";
        showNotification(err, false);
      },
    });
  });
}

/**
 * Opens the service modal in "add" or "edit" mode.
 *
 * Purpose:
 *    - Resets the form and clears validation errors.
 *    - Populates the form fields with service data if provided.
 *    - Sets the modal title and submit button text based on the mode.
 *
 * Args:
 *    - service (object | null): The service data for editing, or null for adding a new service.
 *
 * Updates:
 *    - Prepares the modal and form for either adding or editing a service.
 */
function openServiceModal(service = null) {
  // Reset form validation
  const form = $("#serviceForm");
  form.removeClass("was-validated");
  form.find("input").removeClass("is-invalid");
  form.find(".invalid-feedback").text("");

  if (service) {
    // Edit mode
    $("#serviceModalLabel").text("Edit Service");
    $("#serviceModalSubmit").text("Update");

    // Populate form fields with service data
    $("#service-id").val(service.id);
    $("#service-name").val(service.name);
    $("#service-description").val(service.description);
    $("#service-duration").val(service.duration);
    $("#service-base-price").val(service.base_price);
  } else {
    // Add mode
    $("#serviceModalLabel").text("Add Service");
    $("#serviceModalSubmit").text("Save");

    // Clear form fields
    $("#service-id").val("");
    $("#service-name").val("");
    $("#service-description").val("");
    $("#service-duration").val("");
    $("#service-base-price").val("");
  }

  // Show the modal
  $("#serviceModal").modal("show");
}

/**
 * Initializes the page when the DOM is fully loaded.
 *
 * Purpose:
 *    - Preloads the service list into the table.
 *    - Sets up event listeners for searching, form submission, and deletion.
 */
$(document).ready(function () {
  fetchServices();

  // Search functionality
  $("#searchService").on("keyup", function () {
    var search = $(this).val();
    fetchServices(search);
  });

  createUpdateService(); // Initialize form submission handler

  // Handle delete action
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(fetchServices); // Reload data after deletion
  });
});
