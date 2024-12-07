/**
 * Fetches services from the server and updates the services table.
 *
 * @param {string} [search=""] - The search query to filter services.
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

$(document).ready(function () {
  fetchServices();

  // perform search
  $("#searchService").on("keyup", function () {
    var search = $(this).val();
    fetchServices(search);
  });

  createUpdateService();

  //   handle delete
  $("#deleteRecordBtn").on("click", function (e) {
    e.preventDefault;
    deleteRecord(fetchServices);
  });
});
